"""Logica di consultazione della biglietteria, indipendente dal protocollo MCP.

La connessione è aperta in sola lettura (SQLite mode=ro): per costruzione nessuna funzione può modificare i dati.

Definizioni (fissate qui, non lasciate al modello):
- imbarcato: riga di vendita con check-in eseguito e non annullata;
- persone: biglietti passeggeri (adulti, bambini, conducenti); veicoli: righe dei biglietti con veicolo al seguito, contate
  per mezzo (la quantità dei veicoli nel gestionale è in metri o in unità, quindi non si somma);
- incasso: somma dei pagamenti dei movimenti nella data di vendita, IVA inclusa, al netto degli annullamenti (che sono
  pagamenti negativi registrati nella data dello storno). L'imponibile è scorporato riga per riga con l'aliquota della riga.
"""

from __future__ import annotations

import sqlite3
from collections import defaultdict
from datetime import date, datetime, timedelta
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path
from typing import Literal

from pydantic import BaseModel

from pw26.config import ADESSO, DB_BIGLIETTERIA
from pw26.integrazione.raccordo import Nave, Raccordo, raccordo

CATEGORIA_VEICOLO = {2: "auto", 11: "commerciali", 14: "bus", 26: "moto", 34: "furgoni", 37: "camper"}
PAX = 1
CAUSALE_VENDITA = 1
MAX_GIORNI_INCASSI = 400
Raggruppamento = Literal["giorno", "mese", "tratta", "nave", "categoria", "modalita"]


class ErroreDominio(Exception):
    """Errore di business con un messaggio comprensibile per l'operatore e per il modello."""


class CorsaInfo(BaseModel):
    id_corsa: int
    data: str
    ora: str
    partenza: str
    arrivo: str
    nave: Nave | None
    partita: bool


class Veicolo(BaseModel):
    targa: str
    modello: str | None
    categoria: str
    biglietto: str
    tariffa: str
    residente: bool
    lunghezza_m: float | None
    cliente: str | None
    viaggi: int
    ultimo_viaggio: str | None


class Viaggio(BaseModel):
    corsa: CorsaInfo
    numero_biglietto: str
    imbarcato: bool
    annullato: bool
    prezzo: float


class ViaggiVeicolo(BaseModel):
    targa: str
    dal: str
    al: str
    viaggi: list[Viaggio]


class ConteggioVeicoli(BaseModel):
    categoria: str
    imbarcati: int
    venduti: int


class ImbarcatiCorsa(BaseModel):
    corsa: CorsaInfo
    persone_imbarcate: int
    persone_vendute: int
    veicoli: list[ConteggioVeicoli]
    nota: str


class VoceIncasso(BaseModel):
    voce: str
    totale: float
    imponibile: float


class Incassi(BaseModel):
    dal: str
    al: str
    nave: Nave | None = None
    criterio: str
    totale: float
    imponibile: float
    iva: float
    vendite: int
    annullamenti: int
    dettaglio: list[VoceIncasso]


class ConfrontoIncassi(BaseModel):
    periodo: Incassi
    confronto: Incassi
    differenza: float
    variazione_percentuale: float | None
    nota: str


def _euro(x: Decimal | float) -> float:
    return float(Decimal(str(x)).quantize(Decimal("0.01"), ROUND_HALF_UP))


def _data(testo: str, campo: str) -> date:
    try:
        return date.fromisoformat(testo.strip())
    except (ValueError, AttributeError):
        raise ErroreDominio(f"{campo} non valida: '{testo}'. Usare il formato AAAA-MM-GG.") from None


def _ora(testo: str) -> str:
    t = testo.strip().replace(".", ":")
    try:
        h, m = t.split(":") if ":" in t else (t, "0")
        return f"{int(h):02d}:{int(m):02d}"
    except ValueError:
        raise ErroreDominio(f"Orario non valido: '{testo}'. Usare il formato HH:MM.") from None


class Biglietteria:
    def __init__(self, percorso: str | Path = DB_BIGLIETTERIA, adesso: datetime = ADESSO, navi: Raccordo | None = None) -> None:
        if not Path(percorso).exists():
            raise FileNotFoundError(f"Base dati della biglietteria non trovata: {percorso} (uv run python -m pw26.biglietteria.genera)")
        self.db = sqlite3.connect(f"file:{Path(percorso).resolve()}?mode=ro", uri=True, check_same_thread=False)
        self.db.row_factory = sqlite3.Row
        self.adesso = adesso
        self.navi = navi or raccordo()

    # --- supporto ---------------------------------------------------------------------------------------------
    SQL_CORSA = """SELECT c.id_corsa, c.partenza_data, c.partenza_ora, pp.nome AS partenza, pa.nome AS arrivo, nc.id_nave, t.codice AS tratta
                   FROM corse c JOIN tratte t ON t.id_tratta = c.id_tratta
                   JOIN porti_testi pp ON pp.id_porto = t.id_porto_partenza AND pp.id_lingua = 1
                   JOIN porti_testi pa ON pa.id_porto = t.id_porto_arrivo AND pa.id_lingua = 1
                   LEFT JOIN navi_configurazioni nc ON nc.id_configurazione = c.id_configurazione"""

    def _corsa(self, r: sqlite3.Row) -> CorsaInfo:
        giorno = date.fromisoformat(r["partenza_data"])
        voce = self.navi.da_biglietteria(r["id_nave"], giorno) if r["id_nave"] is not None else None
        partenza = datetime.combine(giorno, datetime.strptime(r["partenza_ora"][:5], "%H:%M").time())
        return CorsaInfo(id_corsa=r["id_corsa"], data=r["partenza_data"], ora=r["partenza_ora"][:5], partenza=r["partenza"].title(),
                         arrivo=r["arrivo"].title(), nave=voce.nave if voce else None, partita=partenza <= self.adesso)

    def _porto(self, testo: str) -> int:
        r = self.db.execute("SELECT id_porto FROM porti_testi WHERE id_lingua = 1 AND (UPPER(nome) = ? OR id_porto IN "
                            "(SELECT id_porto FROM porti WHERE UPPER(codice) = ?))", (testo.strip().upper(),) * 2).fetchone()
        if r is None:
            raise ErroreDominio(f"Porto '{testo}' sconosciuto. Porti: Napoli, Ischia, Casamicciola, Pozzuoli, Procida.")
        return r[0]

    def _targa(self, targa: str) -> sqlite3.Row:
        t = "".join(targa.split()).upper()
        r = self.db.execute("""SELECT tg.*, bt.descrizione AS biglietto, b.id_tipologia_passeggero AS tipo, ta.codice AS tariffa_codice,
                                      ta.nome AS tariffa_nome, cl.ragione_sociale
                               FROM targhe tg JOIN biglietti b ON b.id_biglietto = tg.id_biglietto
                               LEFT JOIN biglietti_testi bt ON bt.id_biglietto = tg.id_biglietto AND bt.id_lingua = 1
                               LEFT JOIN tariffe ta ON ta.id_tariffa = tg.id_tariffa
                               LEFT JOIN clienti cl ON cl.id_cliente = tg.id_cliente
                               WHERE tg.targa = ? AND tg.deleted_at IS NULL""", (t,)).fetchone()
        if r is None:
            raise ErroreDominio(f"Targa {t} non presente nell'archivio veicoli della biglietteria.")
        return r

    # --- tool ---------------------------------------------------------------------------------------------------
    def veicolo(self, targa: str) -> Veicolo:
        r = self._targa(targa)
        v = self.db.execute("""SELECT COUNT(*), MAX(c.partenza_data || ' ' || c.partenza_ora) FROM movimenti_biglietti_dettagli d
                               JOIN corse c ON c.id_corsa = d.id_corsa
                               WHERE d.id_targa = ? AND d.id_causale = ? AND d.deleted_at IS NULL AND d.id_dettaglio_slave IS NULL""",
                            (r["id_targa"], CAUSALE_VENDITA)).fetchone()
        return Veicolo(targa=r["targa"], modello=r["modello"], categoria=CATEGORIA_VEICOLO.get(r["tipo"], "altro"), biglietto=r["biglietto"] or "",
                       tariffa=f"{r['tariffa_nome'].title()} ({r['tariffa_codice']})" if r["tariffa_codice"] else "non registrata",
                       residente=bool(r["registrato"]), lunghezza_m=r["lunghezza_effettiva"], cliente=r["ragione_sociale"],
                       viaggi=v[0], ultimo_viaggio=v[1][:16] if v[1] else None)

    def viaggi_veicolo(self, targa: str, dal: str, al: str) -> ViaggiVeicolo:
        r = self._targa(targa)
        d1, d2 = _data(dal, "Data iniziale"), _data(al, "Data finale")
        if d2 < d1:
            raise ErroreDominio("La data finale precede quella iniziale.")
        righe = self.db.execute(f"""{self.SQL_CORSA}, movimenti_biglietti_dettagli d
                                    WHERE d.id_corsa = c.id_corsa AND d.id_targa = ? AND d.id_causale = ? AND d.deleted_at IS NULL
                                    AND c.partenza_data BETWEEN ? AND ? ORDER BY c.partenza_data, c.partenza_ora""",
                                (r["id_targa"], CAUSALE_VENDITA, d1.isoformat(), d2.isoformat())).fetchall()
        dettagli = {x["id_corsa"]: x for x in self.db.execute(
            "SELECT d.id_corsa, d.numero, d.checkin, d.id_dettaglio_slave, d.prezzo FROM movimenti_biglietti_dettagli d "
            "WHERE d.id_targa = ? AND d.id_causale = ? AND d.deleted_at IS NULL", (r["id_targa"], CAUSALE_VENDITA))}
        viaggi = []
        for x in righe:
            d = dettagli[x["id_corsa"]]
            viaggi.append(Viaggio(corsa=self._corsa(x), numero_biglietto=d["numero"], imbarcato=bool(d["checkin"]) and d["id_dettaglio_slave"] is None,
                                  annullato=d["id_dettaglio_slave"] is not None, prezzo=d["prezzo"]))
        return ViaggiVeicolo(targa=r["targa"], dal=d1.isoformat(), al=d2.isoformat(), viaggi=viaggi)

    def imbarcati_corsa(self, data: str, ora: str, partenza: str | None = None) -> ImbarcatiCorsa:
        giorno, hhmm = _data(data, "Data"), _ora(ora)
        filtro, parametri = "", [giorno.isoformat(), hhmm]
        if partenza:
            filtro, parametri = " AND t.id_porto_partenza = ?", [*parametri, self._porto(partenza)]
        corse = self.db.execute(f"{self.SQL_CORSA} WHERE c.partenza_data = ? AND substr(c.partenza_ora, 1, 5) = ? AND c.deleted_at IS NULL{filtro}",
                                parametri).fetchall()
        if not corse:
            altre = self.db.execute(f"{self.SQL_CORSA} WHERE c.partenza_data = ? AND c.deleted_at IS NULL ORDER BY c.partenza_ora", (giorno.isoformat(),)).fetchall()
            vicine = sorted(altre, key=lambda r: abs(int(r["partenza_ora"][:2]) * 60 + int(r["partenza_ora"][3:5]) - int(hhmm[:2]) * 60 - int(hhmm[3:])))[:4]
            elenco = "; ".join(f"{r['partenza_ora'][:5]} {r['partenza'].title()}-{r['arrivo'].title()}" for r in sorted(vicine, key=lambda r: r["partenza_ora"]))
            raise ErroreDominio(f"Nessuna corsa alle {hhmm} del {giorno.isoformat()}" + (f" da {partenza}" if partenza else "") +
                                (f". Corse più vicine: {elenco}." if elenco else ": in quella data non ci sono corse."))
        if len(corse) > 1:
            elenco = "; ".join(f"{r['partenza'].title()}-{r['arrivo'].title()}" for r in corse)
            raise ErroreDominio(f"Alle {hhmm} del {giorno.isoformat()} partono {len(corse)} corse ({elenco}): indicare il porto di partenza.")
        corsa = self._corsa(corse[0])
        persone_imb = persone_ven = 0
        veicoli: dict[str, list[int]] = defaultdict(lambda: [0, 0])
        for tipo, qta, checkin in self.db.execute(
                """SELECT b.id_tipologia_passeggero, d.quantita, d.checkin FROM movimenti_biglietti_dettagli d
                   JOIN listini_dettaglio ld ON ld.id_log = d.id_log JOIN biglietti b ON b.id_biglietto = ld.id_biglietto
                   WHERE d.id_corsa = ? AND d.id_causale = ? AND d.deleted_at IS NULL AND d.id_dettaglio_slave IS NULL""",
                (corsa.id_corsa, CAUSALE_VENDITA)):
            if tipo == PAX:
                persone_ven += int(qta)
                persone_imb += int(qta) if checkin else 0
            elif tipo in CATEGORIA_VEICOLO:
                v = veicoli[CATEGORIA_VEICOLO[tipo]]
                v[1] += 1
                v[0] += 1 if checkin else 0
        nota = ("Imbarcati = biglietti con check-in eseguito; venduti = biglietti validi non annullati. Le persone comprendono i conducenti, "
                "non l'equipaggio." if corsa.partita else "Corsa non ancora partita: nessun imbarco, i valori venduti sono la prevendita.")
        return ImbarcatiCorsa(corsa=corsa, persone_imbarcate=persone_imb, persone_vendute=persone_ven,
                              veicoli=[ConteggioVeicoli(categoria=k, imbarcati=v[0], venduti=v[1]) for k, v in sorted(veicoli.items())], nota=nota)

    def incassi(self, dal: str, al: str, nave: str | None = None, raggruppa_per: Raggruppamento | None = None) -> Incassi:
        d1, d2 = _data(dal, "Data iniziale"), _data(al, "Data finale")
        filtro = None
        if nave:
            filtro = self.navi.risolvi(nave, d1)
            if filtro is None:
                raise ErroreDominio(f"Nave '{nave}' sconosciuta. Navi: {', '.join(self.navi.elenco())}.")
        if d2 < d1:
            raise ErroreDominio("La data finale precede quella iniziale.")
        if (d2 - d1).days > MAX_GIORNI_INCASSI:
            raise ErroreDominio(f"Periodo troppo lungo: al massimo {MAX_GIORNI_INCASSI} giorni.")
        if d1 > self.adesso.date():
            raise ErroreDominio(f"Il periodo è nel futuro: gli incassi sono disponibili fino al {self.adesso.date().isoformat()}.")
        righe = self.db.execute(
            """SELECT substr(m.data, 1, 10) AS giorno, m.id_movimento, m.id_movimento_master, d.quantita * d.prezzo AS importo, i.percentuale,
                      b.id_tipologia_passeggero AS tipo, t.codice AS tratta, tt.descrizione AS tratta_nome, nc.id_nave, c.partenza_data,
                      pm.nome AS modalita
               FROM movimenti_biglietti m JOIN movimenti_biglietti_dettagli d ON d.id_movimento = m.id_movimento AND d.deleted_at IS NULL
               JOIN ive i ON i.id_iva = d.id_iva JOIN listini_dettaglio ld ON ld.id_log = d.id_log JOIN biglietti b ON b.id_biglietto = ld.id_biglietto
               JOIN corse c ON c.id_corsa = d.id_corsa JOIN tratte t ON t.id_tratta = c.id_tratta
               JOIN tratte_testi tt ON tt.id_tratta = t.id_tratta AND tt.id_lingua = 1
               LEFT JOIN navi_configurazioni nc ON nc.id_configurazione = c.id_configurazione
               LEFT JOIN movimenti_biglietti_pagamenti p ON p.id_movimento = m.id_movimento AND p.deleted_at IS NULL
               LEFT JOIN pagamenti_modalita pm ON pm.id_modalita = p.id_modalita
               WHERE m.deleted_at IS NULL AND m.data >= ? AND m.data < ?""",
            (d1.isoformat(), (d2 + timedelta(days=1)).isoformat())).fetchall()
        totale = imponibile = Decimal(0)
        gruppi: dict[str, list[Decimal]] = defaultdict(lambda: [Decimal(0), Decimal(0)])
        vendite, annullamenti = set(), set()
        for r in righe:
            if filtro and self._voce(r, "nave") != f"{filtro.codice} {filtro.nome}":
                continue
            importo = Decimal(str(r["importo"]))
            netto = importo / (1 + Decimal(r["percentuale"]) / 100)
            totale += importo
            imponibile += netto
            (annullamenti if r["id_movimento_master"] else vendite).add(r["id_movimento"])
            if raggruppa_per:
                voce = self._voce(r, raggruppa_per)
                gruppi[voce][0] += importo
                gruppi[voce][1] += netto
        dettaglio = [VoceIncasso(voce=k, totale=_euro(v[0]), imponibile=_euro(v[1])) for k, v in sorted(gruppi.items(), key=lambda x: -x[1][0])]
        if raggruppa_per in ("giorno", "mese"):
            dettaglio.sort(key=lambda v: v.voce)
        return Incassi(dal=d1.isoformat(), al=d2.isoformat(), nave=filtro.nave if filtro else None,
                       criterio="Pagamenti per data di vendita, IVA inclusa, al netto degli annullamenti registrati nel periodo"
                                + (", solo biglietti delle corse della nave." if filtro else "."),
                       totale=_euro(totale), imponibile=_euro(imponibile), iva=_euro(totale - imponibile), vendite=len(vendite),
                       annullamenti=len(annullamenti), dettaglio=dettaglio)

    def _voce(self, r: sqlite3.Row, per: str) -> str:
        if per == "giorno":
            return r["giorno"]
        if per == "mese":
            return r["giorno"][:7]
        if per == "tratta":
            return r["tratta_nome"]
        if per == "nave":
            voce = self.navi.da_biglietteria(r["id_nave"], date.fromisoformat(r["partenza_data"])) if r["id_nave"] is not None else None
            return f"{voce.codice} {voce.nome}" if voce else "nave non assegnata"
        if per == "categoria":
            return "passeggeri" if r["tipo"] == PAX else CATEGORIA_VEICOLO.get(r["tipo"], "altro")
        return r["modalita"] or "non indicata"

    def confronta_incassi(self, dal: str, al: str, anno_confronto: int | None = None) -> ConfrontoIncassi:
        d1, d2 = _data(dal, "Data iniziale"), _data(al, "Data finale")
        anno = anno_confronto or d1.year - 1
        def sposta(g: date, anno: int) -> date:
            try:
                return g.replace(year=anno)
            except ValueError:  # 29 febbraio
                return g.replace(year=anno, day=28)

        c1, c2 = sposta(d1, anno), sposta(d2, anno + (d2.year - d1.year))
        a, b = self.incassi(d1.isoformat(), d2.isoformat()), self.incassi(c1.isoformat(), c2.isoformat())
        diff = _euro(Decimal(str(a.totale)) - Decimal(str(b.totale)))
        perc = _euro(Decimal(str(diff)) / Decimal(str(b.totale)) * 100) if b.totale else None
        giorni = "lun mar mer gio ven sab dom".split()
        nota = (f"Confronto sulle stesse date di calendario: {d1.isoformat()} ({giorni[d1.weekday()]}) con {c1.isoformat()} ({giorni[c1.weekday()]}). "
                "I giorni della settimana possono differire.")
        return ConfrontoIncassi(periodo=a, confronto=b, differenza=diff, variazione_percentuale=perc, nota=nota)
