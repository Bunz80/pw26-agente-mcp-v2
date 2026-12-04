"""Logica dell'ERP (protocollo dei sinistri, turni e costo del personale, acquisti), indipendente dal protocollo MCP.

Regole fissate qui, non lasciate al modello:
- numero di protocollo: {prefisso}-{anno}-{progressivo a 3 cifre}, contatore annuale per sezione (sequential_numbers), assegnato
  in una transazione BEGIN IMMEDIATE come nell'ERP di riferimento;
- un sinistro con la stessa targa e la stessa data dell'evento non si registra due volte;
- costo di un turno = ore ordinarie × base + ore oltre la soglia giornaliera del contratto × overtime + ore notturne (22-6) ×
  night_shift + ore in giorno festivo (causale FES) × holiday_pay + buono pasto se il turno dura almeno 6 ore. Un turno che
  finisce prima di iniziare termina il giorno dopo. Le assenze (ferie, malattia, permessi) non sono comprese.
"""

from __future__ import annotations

import json
import re
import sqlite3
from collections import defaultdict
from datetime import date, datetime, time, timedelta
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path
from typing import Literal

from pydantic import BaseModel

from pw26.config import ADESSO, DB_ERP
from pw26.integrazione.raccordo import Nave, Raccordo, raccordo

TIPI_SINISTRO = ("Autovettura", "Autocarro", "Moto", "Bus", "Infortunio")
STATI_SINISTRO = ("aperto", "in istruttoria", "in trattativa", "transatto", "respinto", "chiuso")
TARGA = re.compile(r"^[A-Z]{2}\d{3}[A-Z]{2}$")
BIGLIETTO = re.compile(r"^GL\d{11}$")
ORE_BUONO_PASTO = 6
RaggruppaCosti = Literal["unita", "mansione", "mese"]
RaggruppaAcquisti = Literal["nave", "fornitore", "categoria", "mese"]


class ErroreDominio(Exception):
    """Errore di business con un messaggio comprensibile per l'operatore e per il modello."""


class Sinistro(BaseModel):
    protocollo: str
    data_protocollo: str
    data_evento: str | None
    nave: Nave | None
    luogo: str | None
    tipo: str | None
    evento: str | None
    targa: str | None
    biglietto: str | None
    utente: str | None
    valore: float | None
    stato: str | None
    esito: str | None
    studio_legale: str | None


class ElencoSinistri(BaseModel):
    criterio: str
    sinistri: list[Sinistro]


class Turno(BaseModel):
    mansione: str
    dipendente: str
    inizio: str | None
    fine: str | None
    durata: str | None  # "10 h 35 min": le ore decimali (10.58) vengono lette male dai modelli
    causale: str


class Equipaggio(BaseModel):
    nave: Nave
    data: str
    in_servizio: list[Turno]
    assenti: list[Turno]


class VoceCosto(BaseModel):
    voce: str
    turni: int
    ore_ordinarie: float
    ore_straordinarie: float
    ore_notturne: float
    buoni_pasto: int
    costo: float


class CostoPersonale(BaseModel):
    dal: str
    al: str
    unita: str
    criterio: str
    costo: float
    ore_lavorate: float
    dettaglio: list[VoceCosto]


class VoceAcquisto(BaseModel):
    voce: str
    ordini: int
    imponibile: float


class Acquisti(BaseModel):
    dal: str
    al: str
    nave: Nave | None
    criterio: str
    ordini: int
    imponibile: float
    iva: float
    totale: float
    dettaglio: list[VoceAcquisto]


def _euro(x: Decimal | float) -> float:
    return float(Decimal(str(x)).quantize(Decimal("0.01"), ROUND_HALF_UP))


def _data(testo: str, campo: str) -> date:
    try:
        return date.fromisoformat(testo.strip())
    except (ValueError, AttributeError):
        raise ErroreDominio(f"{campo} non valida: '{testo}'. Usare il formato AAAA-MM-GG.") from None


def _periodo(dal: str, al: str) -> tuple[date, date]:
    d1, d2 = _data(dal, "Data iniziale"), _data(al, "Data finale")
    if d2 < d1:
        raise ErroreDominio("La data finale precede quella iniziale.")
    return d1, d2


def _durata(ore: float | None) -> str | None:
    if ore is None:
        return None
    minuti = round(ore * 60)
    return f"{minuti // 60} h {minuti % 60:02d} min"


def notturne(inizio: datetime, fine: datetime) -> float:
    """Ore nelle fasce 22-24 e 0-6 (fine già normalizzata al giorno dopo), come nel calcolatore dell'ERP di riferimento."""
    ore, giorno = 0.0, inizio.date()
    while datetime.combine(giorno, time()) < fine:
        for a, b in ((time(0), time(6)), (time(22), None)):
            fa = datetime.combine(giorno, a)
            fb = datetime.combine(giorno + timedelta(days=1), time()) if b is None else datetime.combine(giorno, b)
            ore += max(0.0, (min(fine, fb) - max(inizio, fa)).total_seconds() / 3600)
        giorno += timedelta(days=1)
    return round(ore, 2)


def intervallo(giorno: date, inizio: str, fine: str) -> tuple[datetime, datetime]:
    a = datetime.combine(giorno, time.fromisoformat(inizio))
    b = datetime.combine(giorno, time.fromisoformat(fine))
    return a, b + timedelta(days=1) if b <= a else b


class Erp:
    def __init__(self, percorso: str | Path = DB_ERP, adesso: datetime = ADESSO, navi: Raccordo | None = None, sola_lettura: bool = False) -> None:
        if not Path(percorso).exists():
            raise FileNotFoundError(f"Base dati dell'ERP non trovata: {percorso} (uv run python -m pw26.erp.genera)")
        modo = "ro" if sola_lettura else "rw"
        self.db = sqlite3.connect(f"file:{Path(percorso).resolve()}?mode={modo}", uri=True, check_same_thread=False, isolation_level=None)
        self.db.row_factory = sqlite3.Row
        self.adesso = adesso
        self.navi = navi or raccordo()

    def _nave(self, testo: str, giorno: date | None = None):
        v = self.navi.risolvi(testo, giorno)
        if v is None:
            raise ErroreDominio(f"Nave '{testo}' sconosciuta. Navi: {', '.join(self.navi.elenco())}.")
        return v

    # --- sinistri ----------------------------------------------------------------------------------------------------
    def _sinistro(self, r: sqlite3.Row) -> Sinistro:
        c = json.loads(r["custom_fields"] or "{}")
        giorno = date.fromisoformat(c["data_evento"]) if c.get("data_evento") else None
        voce = self.navi.cerca_nel_testo(c.get("luogo") or "", giorno)
        return Sinistro(protocollo=r["code"], data_protocollo=r["created_at"][:10], data_evento=c.get("data_evento"), nave=voce.nave if voce else None,
                        luogo=c.get("luogo"), tipo=c.get("tipo"), evento=c.get("evento"), targa=c.get("targa"), biglietto=c.get("biglietto"),
                        utente=c.get("utente"), valore=c.get("valore"), stato=c.get("status"), esito=c.get("esito"), studio_legale=c.get("studio_legale"))

    def cerca_sinistri(self, dal: str | None = None, al: str | None = None, targa: str | None = None, nave: str | None = None,
                       stato: str | None = None) -> ElencoSinistri:
        if not any((dal, al, targa, nave, stato)):
            raise ErroreDominio("Indicare almeno un criterio: periodo (dal/al), targa, nave o stato.")
        righe = self.db.execute("SELECT * FROM protocols WHERE section = 'Sinistri' AND deleted_at IS NULL ORDER BY created_at").fetchall()
        sinistri = [self._sinistro(r) for r in righe]
        criteri = []
        if dal or al:
            d1, d2 = _periodo(dal or al, al or dal)
            sinistri = [s for s in sinistri if d1.isoformat() <= s.data_protocollo <= d2.isoformat()
                        or (s.data_evento and d1.isoformat() <= s.data_evento <= d2.isoformat())]
            criteri.append(f"protocollati o avvenuti tra {d1.isoformat()} e {d2.isoformat()}")
        if targa:
            t = "".join(targa.split()).upper()
            sinistri = [s for s in sinistri if (s.targa or "").upper() == t]
            criteri.append(f"targa {t}")
        if nave:
            v = self._nave(nave)
            sinistri = [s for s in sinistri if s.nave and s.nave.codice == v.codice]
            criteri.append(f"nave {v.nome}")
        if stato:
            sinistri = [s for s in sinistri if (s.stato or "").lower() == stato.strip().lower()]
            criteri.append(f"stato {stato}")
        return ElencoSinistri(criterio="Sinistri " + ", ".join(criteri) + ".", sinistri=sinistri)

    def registra_sinistro(self, data_evento: str, nave: str, tipo: str, evento: str, utente: str, targa: str | None = None,
                          biglietto: str | None = None, luogo: str | None = None, descrizione: str | None = None, valore: float | None = None) -> Sinistro:
        giorno = _data(data_evento, "Data dell'evento")
        if giorno > self.adesso.date():
            raise ErroreDominio("La data dell'evento è nel futuro.")
        v = self._nave(nave, giorno)
        tipo = next((t for t in TIPI_SINISTRO if t.lower() == tipo.strip().lower()), None) or ""
        if not tipo:
            raise ErroreDominio(f"Tipo di sinistro non valido. Valori ammessi: {', '.join(TIPI_SINISTRO)}.")
        t = "".join(targa.split()).upper() if targa else None
        if tipo != "Infortunio" and not t:
            raise ErroreDominio("Per un sinistro su un veicolo serve la targa.")
        if t and not TARGA.match(t):
            raise ErroreDominio(f"Targa '{targa}' non valida: formato atteso AA123BB.")
        if biglietto and not BIGLIETTO.match(biglietto.strip().upper()):
            raise ErroreDominio(f"Numero di biglietto '{biglietto}' non valido: formato atteso GL seguito da 11 cifre.")
        if not evento.strip() or not utente.strip():
            raise ErroreDominio("Indicare l'evento e il nominativo di chi segnala il sinistro.")
        campi = {"utente": utente.strip(), "evento": evento.strip(), "data_evento": giorno.isoformat(), "luogo": (luogo or "").strip() + f" M/N {v.nome}".rstrip(),
                 "tipo": tipo, "targa": t, "biglietto": biglietto.strip().upper() if biglietto else None, "descrizione": descrizione,
                 "valore": valore, "studio_legale": None, "status": "aperto", "esito": None}
        campi["luogo"] = campi["luogo"].strip()
        ts = self.adesso.isoformat(sep=" ", timespec="seconds")
        self.db.execute("BEGIN IMMEDIATE")
        try:
            if t:
                for r in self.db.execute("SELECT code, custom_fields FROM protocols WHERE section = 'Sinistri' AND deleted_at IS NULL"):
                    c = json.loads(r["custom_fields"] or "{}")
                    if c.get("targa") == t and c.get("data_evento") == giorno.isoformat():
                        raise ErroreDominio(f"Esiste già il sinistro {r['code']} per la targa {t} del {giorno.isoformat()}: non registrato di nuovo.")
            anno = self.adesso.year
            r = self.db.execute("SELECT last FROM sequential_numbers WHERE key = 'SN' AND year = ?", (anno,)).fetchone()
            prog = (r[0] if r else 0) + 1
            self.db.execute("INSERT INTO sequential_numbers (key, year, last) VALUES ('SN', ?, ?) ON CONFLICT (key, year) DO UPDATE SET last = excluded.last",
                            (anno, prog))
            codice = f"SN-{anno}-{prog:03d}"
            self.db.execute("INSERT INTO protocols (section, code, progressive, year, protocol_setting_id, custom_fields, created_by, created_at, updated_at) "
                            "VALUES ('Sinistri', ?, ?, ?, 1, ?, 'assistente', ?, ?)", (codice, prog, anno, json.dumps(campi, ensure_ascii=False), ts, ts))
            self.db.execute("COMMIT")
        except BaseException:
            self.db.execute("ROLLBACK")
            raise
        return self._sinistro(self.db.execute("SELECT * FROM protocols WHERE code = ?", (codice,)).fetchone())

    def collega_biglietto(self, protocollo: str, biglietto: str) -> Sinistro:
        numero = biglietto.strip().upper()
        if not BIGLIETTO.match(numero):
            raise ErroreDominio(f"Numero di biglietto '{biglietto}' non valido: formato atteso GL seguito da 11 cifre.")
        self.db.execute("BEGIN IMMEDIATE")
        try:
            r = self.db.execute("SELECT * FROM protocols WHERE code = ? AND section = 'Sinistri' AND deleted_at IS NULL", (protocollo.strip().upper(),)).fetchone()
            if r is None:
                raise ErroreDominio(f"Sinistro {protocollo} non trovato.")
            c = json.loads(r["custom_fields"] or "{}")
            if c.get("biglietto") == numero:
                raise ErroreDominio(f"Il biglietto {numero} è già collegato al sinistro {r['code']}.")
            if c.get("biglietto"):
                raise ErroreDominio(f"Il sinistro {r['code']} ha già il biglietto {c['biglietto']}: non viene sostituito.")
            c["biglietto"] = numero
            self.db.execute("UPDATE protocols SET custom_fields = ?, updated_at = ? WHERE id = ?",
                            (json.dumps(c, ensure_ascii=False), self.adesso.isoformat(sep=" ", timespec="seconds"), r["id"]))
            self.db.execute("COMMIT")
        except BaseException:
            self.db.execute("ROLLBACK")
            raise
        return self._sinistro(self.db.execute("SELECT * FROM protocols WHERE id = ?", (r["id"],)).fetchone())

    # --- personale ---------------------------------------------------------------------------------------------------
    SQL_TURNI = """SELECT ws.*, u.first_name || ' ' || u.last_name AS dipendente, q.name AS mansione, wc.code AS causale, wc.is_absence,
                          wu.name AS unita, wu.id AS id_unita
                   FROM work_shifts ws JOIN users u ON u.id = ws.user_id JOIN agreements a ON a.id = ws.agreement_id
                   JOIN qualifications q ON q.id = a.qualification_id JOIN work_codes wc ON wc.id = ws.work_code_id
                   JOIN work_units wu ON wu.id = ws.work_unit_id WHERE ws.deleted_at IS NULL"""

    def equipaggio(self, nave: str, data: str) -> Equipaggio:
        giorno = _data(data, "Data")
        v = self._nave(nave, giorno)
        righe = self.db.execute(f"{self.SQL_TURNI} AND ws.work_unit_id = ? AND ws.shift_date = ? ORDER BY ws.time_start, q.id", (v.erp_id_unita, giorno.isoformat())).fetchall()
        if not righe:
            raise ErroreDominio(f"Nessun turno registrato per la M/N {v.nome} il {giorno.isoformat()}: la nave non era in servizio o i turni non sono stati inseriti.")
        turno = lambda r: Turno(mansione=r["mansione"], dipendente=r["dipendente"], inizio=r["time_start"], fine=r["time_end"],
                                 durata=_durata(r["time_duration"]), causale=r["causale"])  # noqa: E731
        return Equipaggio(nave=v.nave, data=giorno.isoformat(), in_servizio=[turno(r) for r in righe if not r["is_absence"]],
                          assenti=[turno(r) for r in righe if r["is_absence"]])

    def _unita(self, testo: str | None) -> tuple[list[int] | None, str]:
        if not testo:
            return None, "tutte le unità"
        v = self.navi.risolvi(testo)
        if v:
            return [v.erp_id_unita], f"M/N {v.nome}"
        t = testo.strip().lower()
        if t in ("navi", "flotta", "bordo"):
            return [r[0] for r in self.db.execute("SELECT id FROM work_units WHERE parent_id = 100")], "personale di bordo (tutte le navi)"
        r = self.db.execute("SELECT id, name FROM work_units WHERE LOWER(name) = ? OR LOWER(code) = ? OR LOWER(name) LIKE ?", (t, t, f"%{t}%")).fetchall()
        if len(r) == 1:
            return [r[0]["id"]], r[0]["name"]
        nomi = [x[0] for x in self.db.execute("SELECT name FROM work_units WHERE parent_id IS NOT NULL ORDER BY id")]
        raise ErroreDominio(f"Unità '{testo}' " + ("ambigua" if r else "sconosciuta") + f". Unità: {', '.join(nomi)}.")

    def costo_personale(self, dal: str, al: str, unita: str | None = None, raggruppa_per: RaggruppaCosti = "unita") -> CostoPersonale:
        d1, d2 = _periodo(dal, al)
        if (d2 - d1).days > 400:
            raise ErroreDominio("Periodo troppo lungo: al massimo 400 giorni.")
        ids, nome = self._unita(unita)
        tariffe: dict[int, dict[str, float]] = defaultdict(dict)
        for ag, tipo, importo in self.db.execute("SELECT agreement_id, type, amount FROM agreement_salaries"):
            tariffe[ag][tipo] = importo
        soglie = dict(self.db.execute("SELECT id, threshold_daily_hours FROM agreements"))
        filtro = f" AND ws.work_unit_id IN ({','.join('?' * len(ids))})" if ids else ""
        righe = self.db.execute(f"{self.SQL_TURNI} AND wc.is_absence = 0 AND ws.shift_date BETWEEN ? AND ?{filtro}",
                                [d1.isoformat(), d2.isoformat(), *(ids or [])]).fetchall()
        gruppi: dict[str, list] = defaultdict(lambda: [0, Decimal(0), Decimal(0), Decimal(0), 0, Decimal(0)])
        for r in righe:
            if not r["time_start"] or not r["time_end"]:
                continue
            a, b = intervallo(date.fromisoformat(r["shift_date"]), r["time_start"], r["time_end"])
            ore = Decimal(str(round((b - a).total_seconds() / 3600, 2)))
            soglia = Decimal(str(soglie.get(r["agreement_id"], 8)))
            straord = max(Decimal(0), ore - soglia) if r["causale"] in ("LAV", "FES") else ore
            ordinarie = ore - straord
            nott = Decimal(str(notturne(a, b)))
            t = {k: Decimal(str(x)) for k, x in tariffe[r["agreement_id"]].items()}
            costo = ordinarie * t.get("base", 0) + straord * t.get("overtime", 0) + nott * t.get("night_shift", 0)
            if r["causale"] in ("FES", "SRT"):
                costo += ore * t.get("holiday_pay", 0)
            buono = ore >= ORE_BUONO_PASTO
            costo += t.get("meal_voucher", 0) if buono else 0
            chiave = {"unita": r["unita"], "mansione": r["mansione"], "mese": r["shift_date"][:7]}[raggruppa_per]
            g = gruppi[chiave]
            g[0] += 1
            g[1] += ordinarie
            g[2] += straord
            g[3] += nott
            g[4] += int(buono)
            g[5] += costo
        dettaglio = [VoceCosto(voce=k, turni=g[0], ore_ordinarie=_euro(g[1]), ore_straordinarie=_euro(g[2]), ore_notturne=_euro(g[3]), buoni_pasto=g[4],
                               costo=_euro(g[5])) for k, g in gruppi.items()]
        dettaglio.sort(key=lambda x: x.voce if raggruppa_per == "mese" else -x.costo)
        return CostoPersonale(dal=d1.isoformat(), al=d2.isoformat(), unita=nome,
                              criterio="Turni di lavoro (escluse le assenze): ore ordinarie × costo orario, ore oltre la soglia giornaliera × "
                                       "costo straordinario, maggiorazioni notturna (22-6) e festiva, buono pasto per turni di almeno 6 ore.",
                              costo=_euro(sum(g[5] for g in gruppi.values())), ore_lavorate=_euro(sum(g[1] + g[2] for g in gruppi.values())), dettaglio=dettaglio)

    # --- acquisti ----------------------------------------------------------------------------------------------------
    def acquisti(self, dal: str, al: str, nave: str | None = None, raggruppa_per: RaggruppaAcquisti = "fornitore") -> Acquisti:
        d1, d2 = _periodo(dal, al)
        v = self._nave(nave) if nave else None
        filtro, par = "", [d1.isoformat(), (d2 + timedelta(days=1)).isoformat()]
        if v:
            filtro = f" AND o.warehouse_id IN ({','.join('?' * len(v.magazzini))})"
            par += list(v.magazzini)
        righe = self.db.execute(f"""SELECT o.*, cc.name AS fornitore, cc.categories FROM orders o JOIN company_customers cc ON cc.id = o.company_customer_id
                                    WHERE o.type = 'purchase' AND o.deleted_at IS NULL AND o.status NOT IN ('cancelled', 'deleted', 'draft', 'rejected')
                                    AND o.order_at >= ? AND o.order_at < ?{filtro}""", par).fetchall()
        gruppi: dict[str, list] = defaultdict(lambda: [0, Decimal(0)])
        imponibile = iva = Decimal(0)
        for r in righe:
            imponibile += Decimal(str(r["subtotal_taxable"]))
            iva += Decimal(str(r["subtotal_vat"]))
            if raggruppa_per == "nave":
                n = self.navi.da_magazzino_erp(r["warehouse_id"])
                chiave = f"{n.codice} {n.nome}" if n else "depositi di terra"
            elif raggruppa_per == "categoria":
                chiave = ", ".join(json.loads(r["categories"] or "[]")) or "non classificato"
            elif raggruppa_per == "mese":
                chiave = r["order_at"][:7]
            else:
                chiave = r["fornitore"]
            gruppi[chiave][0] += 1
            gruppi[chiave][1] += Decimal(str(r["subtotal_taxable"]))
        dettaglio = [VoceAcquisto(voce=k, ordini=g[0], imponibile=_euro(g[1])) for k, g in gruppi.items()]
        dettaglio.sort(key=lambda x: x.voce if raggruppa_per == "mese" else -x.imponibile)
        return Acquisti(dal=d1.isoformat(), al=d2.isoformat(), nave=v.nave if v else None,
                        criterio="Ordini di acquisto per data dell'ordine, esclusi annullati e bozze; una nave comprende tutti i suoi magazzini.",
                        ordini=len(righe), imponibile=_euro(imponibile), iva=_euro(iva), totale=_euro(imponibile + iva), dettaglio=dettaglio)
