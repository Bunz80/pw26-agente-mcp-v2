"""Costruisce la base dati SQLite della biglietteria di "Golfo Linee Marittime" (v2).

- Dati di riferimento (porti, navi pseudonime, tratte, orari 2026, configurazioni, listini): data/riferimento/biglietteria/*.csv,
  gli stessi della v1. Gli orari 2025 sono quelli del 2026 spostati di 364 giorni (stesso giorno della settimana).
- Vendite (movimenti) con righe, targhe, check-in e pagamenti: generate da zero con Faker, calibrate solo su statistiche
  aggregate (quota mensile e mix delle tipologie, data/riferimento/biglietteria/calibrazione.json). Nessuna riga reale.
- Parametri dimostrativi, non derivati dal gestionale: passeggeri medi per corsa, quota di veicoli dei residenti,
  modalità di pagamento allo sportello, quota di annullamenti, prezzi 2025 pari al 96% di quelli 2026.
- Due targhe fisse per gli scenari: AA123BB (auto, sulla Ischia-Pozzuoli delle 08:10 del 15/08/2026) e BB333FF
  (mezzo commerciale di un residente, ogni lunedì di novembre 2026 sulla Casamicciola-Pozzuoli).

Uso:  uv run python -m pw26.biglietteria.genera [--db data/biglietteria.db] [--passeggeri-medi 18]
"""

from __future__ import annotations

import argparse
import csv
import json
import random
import sqlite3
from collections import defaultdict
from datetime import date, datetime, time, timedelta
from pathlib import Path

from faker import Faker

from pw26.config import ADESSO, DATI, DB_BIGLIETTERIA

DIR_RIF = DATI / "riferimento" / "biglietteria"
SCHEMA = Path(__file__).with_name("schema.sql")
CREATO = "2025-01-01 00:00:00"

PORTI_PASSEGGERI = {1, 2, 41, 44, 47}  # Napoli, Casamicciola, Ischia, Pozzuoli, Procida
POSTAZIONE_PORTO = {44: "01", 41: "02", 1: "03", 47: "04", 2: "05"}  # biglietteria del porto di partenza
POSTAZIONE_WEB = "09"
IVA_PER_TIPOLOGIA = {1: 32, 2: 35, 26: 35, 37: 35, 11: 38, 14: 38, 34: 38}
IVA_DEFAULT = 8
PAX, AUTO, COMMERCIALE, MOTO, FURGONE, CAMPER, BUS = 1, 2, 11, 26, 34, 37, 14
VEICOLI = {AUTO, COMMERCIALE, MOTO, FURGONE, CAMPER, BUS}
ID_ADULTO, ID_BAMBINO = 14, 17
CAUSALE_VENDITA, CAUSALE_ANNULLAMENTO = 1, 2
CONTANTI, CARTA, ONLINE, SALDO_AGENZIA = 1, 3, 6, 5
MODALITA_SPORTELLO = ((CONTANTI, 0.45), (CARTA, 0.40), (SALDO_AGENZIA, 0.15))  # dimostrativo
QUOTA_ONLINE = 0.25            # vendite online (postazione web, giorni prima della partenza): dimostrativo
QUOTA_RESIDENTI = 0.35         # passeggeri e veicoli con tariffa residente: dimostrativo
QUOTA_ANNULLATE = 0.015        # vendite annullate prima della partenza: dimostrativo
QUOTA_NO_SHOW = 0.03           # righe di corse partite senza check-in: dimostrativo
PREZZI_2025 = 0.96
GIORNI_PREVENDITA = 30         # oltre ADESSO si vendono solo le corse dei prossimi 30 giorni
SCOSTAMENTO_2025 = 364
MODELLI = {AUTO: ["Fiat Panda", "VW Golf", "Renault Clio", "Toyota Yaris", "Fiat 500", "Lancia Ypsilon", "Peugeot 208"],
           MOTO: ["Piaggio Beverly", "Honda SH", "Yamaha T-Max", "Kymco Agility"],
           COMMERCIALE: ["Iveco Daily", "Iveco Eurocargo", "Mercedes Atego", "MAN TGL"],
           FURGONE: ["Fiat Ducato", "Ford Transit", "Renault Master", "Fiat Doblò"],
           CAMPER: ["Laika Kreos", "Hymer B", "Elnagh Baron"], BUS: ["Iveco Crossway", "Setra S 415"]}
LUNGHEZZE = {AUTO: (3.6, 4.9), MOTO: (1.9, 2.3), COMMERCIALE: (5.5, 12.0), FURGONE: (4.5, 6.5), CAMPER: (6.0, 7.5), BUS: (9.0, 13.0)}


def leggi_csv(nome: str) -> list[dict[str, str]]:
    with open(DIR_RIF / f"{nome}.csv", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f, delimiter=";"))


def valore(v: str) -> object:
    if v in ("", "NULL", "None"):
        return None
    for tipo in (int, float):
        try:
            return tipo(v)
        except ValueError:
            pass
    return v


class Generatore:
    def __init__(self, db: sqlite3.Connection, seme: int, passeggeri_medi: float) -> None:
        self.db, self.passeggeri_medi = db, passeggeri_medi
        self.rnd = random.Random(seme)
        self.fake = Faker("it_IT")
        Faker.seed(seme)
        self.cal = json.loads((DIR_RIF / "calibrazione.json").read_text(encoding="utf-8"))
        self.colonne: dict[str, list[str]] = {}
        self.contatori: dict[str, int] = defaultdict(int)

    def inserisci(self, tabella: str, riga: dict[str, object]) -> int:
        if tabella not in self.colonne:
            self.colonne[tabella] = [r[1] for r in self.db.execute(f"PRAGMA table_info({tabella})")]
        dati = {k: v for k, v in riga.items() if k in self.colonne[tabella]}
        for c in ("created_at", "updated_at"):
            if c in self.colonne[tabella]:
                dati.setdefault(c, CREATO)
        return self.db.execute(f"INSERT INTO {tabella} ({', '.join(dati)}) VALUES ({', '.join('?' * len(dati))})", list(dati.values())).lastrowid

    # --- dati di riferimento -------------------------------------------------------------------------------------
    def carica_riferimento(self) -> None:
        for nome in ("navi", "navi_configurazioni", "navi_sezioni", "navi_configurazioni_sezioni", "navi_configurazioni_sezioni_biglietti",
                     "tratte_navi", "stagioni", "tariffe", "biglietti", "listini_codici", "listini_dettaglio", "ive", "pagamenti_modalita"):
            for r in leggi_csv(nome):
                self.inserisci(nome, {k: valore(v) for k, v in r.items()})
        for r in leggi_csv("biglietti_testi"):
            self.inserisci("biglietti_testi", {k: valore(v) for k, v in r.items()})
        for r in leggi_csv("porti"):
            self.inserisci("porti", {"id_porto": int(r["id_porto"]), "codice": r["codice"]})
            self.inserisci("porti_testi", {"id_porto": int(r["id_porto"]), "id_lingua": 1, "nome": r["nome"]})
        for r in leggi_csv("tratte"):
            riga = {k: valore(v) for k, v in r.items() if k != "descrizione"}
            self.inserisci("tratte", riga)
            self.inserisci("tratte_testi", {"id_tratta": riga["id_tratta"], "id_lingua": 1, "descrizione": r["descrizione"]})
        for r in leggi_csv("passeggeri_tipologie"):
            idt = int(r["id_tipologia_passeggero"])
            self.inserisci("passeggeri_tipologie", {"id_tipologia_passeggero": idt, "id_macro_tipologia_passeggero": valore(r["id_macro_tipologia_passeggero"])})
            self.inserisci("passeggeri_tipologie_testi", {"id_tipologia_passeggero": idt, "id_lingua": 1, "nome": r["nome"], "um": r["um"]})
        # corse 2026 dal riferimento; 2025 = stesso orario 364 giorni prima (id = id 2026 - 100000)
        for r in leggi_csv("corse"):
            riga = {k: valore(v) for k, v in r.items()}
            self.inserisci("corse", riga)
            prima = date.fromisoformat(riga["partenza_data"]) - timedelta(days=SCOSTAMENTO_2025)
            self.inserisci("corse", {**riga, "id_corsa": riga["id_corsa"] - 100000, "partenza_data": prima.isoformat(),
                                     "id_corsa_periodica": None, "flag_chiuso": 1})

    def genera_prezzi(self) -> None:
        """Prezzi dei listini dalla calibrazione (medie perturbate); in mancanza, media della tipologia. Come nella v1."""
        prezzi = self.cal["prezzi"]
        tipologia = dict(self.db.execute("SELECT id_biglietto, id_tipologia_passeggero FROM biglietti"))
        medie: dict[int, list[float]] = defaultdict(list)
        for chiave, (p, _, _) in prezzi.items():
            b = int(chiave.split("|")[0])
            if p > 0 and b in tipologia:
                medie[tipologia[b]].append(p)
        for id_dett, id_big, id_tar in self.db.execute("SELECT id_dettaglio, id_biglietto, id_tariffa FROM listini_dettaglio").fetchall():
            p, par, prev = prezzi.get(f"{id_big}|{id_tar}", [0.0, 0.0, 0.0])
            if p <= 0:
                p = round(self.rnd.choice(medie.get(tipologia.get(id_big), [10.0])) * 2) / 2
                par, prev = round(p * 1.9 * 2) / 2, 1.0
            id_log = self.inserisci("listini_dettaglio_log", {"id_dettaglio": id_dett, "prezzo": p, "prezzo_ar": par, "prezzo_prevendita": prev})
            self.db.execute("UPDATE listini_dettaglio SET id_log = ? WHERE id_dettaglio = ?", (id_log, id_dett))
        for id_big, tipo in self.db.execute("SELECT id_biglietto, id_tipologia_passeggero FROM biglietti").fetchall():
            for (id_tratta,) in self.db.execute("SELECT id_tratta FROM tratte").fetchall():
                self.inserisci("biglietti_tratte_ive", {"id_biglietto": id_big, "id_tratta": id_tratta, "id_iva": IVA_PER_TIPOLOGIA.get(tipo, IVA_DEFAULT)})

    # --- anagrafiche ---------------------------------------------------------------------------------------------
    def genera_clienti(self, quanti: int) -> list[int]:
        """Aziende di trasporto e agenzie (i privati allo sportello non sono clienti anagrafati)."""
        ids = []
        for i in range(quanti):
            ragione = self.fake.company()
            slug = "".join(c for c in ragione.lower() if c.isalnum())[:20] or f"cliente{i}"
            ids.append(self.inserisci("clienti", {"ragione_sociale": ragione, "partita_iva": self.fake.company_vat()[2:], "email": f"{slug}{i}@esempio.test",
                                                  "indirizzo": self.fake.street_address(), "cap": self.fake.postcode(), "citta": self.fake.city(),
                                                  "provincia": self.fake.state_abbr(), "stato": "Italia", "id_tipologia_cliente": 1, "id_nazione": "IT"}))
        return ids

    def targa(self, tipo: int, id_biglietto: int, id_tariffa: int, residente: bool, id_cliente: int | None, testo: str | None = None) -> int:
        lmin, lmax = LUNGHEZZE[tipo]
        fascia = self.db.execute("SELECT lunghezza_min, lunghezza_max FROM biglietti WHERE id_biglietto = ?", (id_biglietto,)).fetchone()
        if fascia and fascia[1] and float(fascia[1]) > 0:  # lunghezza coerente con la fascia del biglietto ("fino a 4,50 m")
            lmin, lmax = max(float(fascia[0] or 0), lmax / 3), float(fascia[1])
        if testo and (esiste := self.db.execute("SELECT id_targa FROM targhe WHERE targa = ?", (testo,)).fetchone()):
            return esiste[0]
        while True:
            t = testo or self.fake.license_plate().replace(" ", "").upper()
            if not self.db.execute("SELECT 1 FROM targhe WHERE targa = ?", (t,)).fetchone():
                break
        return self.inserisci("targhe", {"targa": t, "modello": self.rnd.choice(MODELLI[tipo]), "id_biglietto": id_biglietto, "id_tariffa": id_tariffa,
                                         "id_cliente": id_cliente, "registrato": int(residente), "lunghezza_effettiva": round(self.rnd.uniform(lmin, lmax), 2)})

    # --- vendite -------------------------------------------------------------------------------------------------
    def offerta(self) -> tuple[dict, dict, dict]:
        """Biglietti vendibili per corsa: listino della corsa ∩ configurazione della nave (come nella v1)."""
        tipo_biglietto = {r[0]: r[1] for r in self.db.execute("SELECT id_biglietto, id_tipologia_passeggero FROM biglietti WHERE flag_attivo = 1")}
        listino: dict[tuple[int, int], dict[int, tuple[int, float]]] = defaultdict(dict)
        for id_lis, id_big, id_tar, id_log, prezzo in self.db.execute(
                "SELECT d.id_listino, d.id_biglietto, d.id_tariffa, d.id_log, l.prezzo FROM listini_dettaglio d "
                "JOIN listini_dettaglio_log l ON l.id_log = d.id_log WHERE l.prezzo > 0"):
            listino[(id_lis, id_tar)].setdefault(id_big, (id_log, prezzo))
        in_configurazione: dict[int, set[int]] = defaultdict(set)
        for id_conf, id_big in self.db.execute("SELECT s.id_configurazione, b.id_biglietto FROM navi_configurazioni_sezioni s "
                                               "JOIN navi_configurazioni_sezioni_biglietti b ON b.id_ncs = s.id_ncs"):
            in_configurazione[id_conf].add(id_big)
        return tipo_biglietto, listino, in_configurazione

    def numero(self, anno: int, postazione: str) -> str:
        chiave = f"{anno % 100:02d}{postazione}"
        self.contatori[chiave] += 1
        return f"GL{chiave}{self.contatori[chiave]:07d}"

    def genera_vendite(self, clienti: list[int]) -> None:
        tipo_biglietto, listino, in_configurazione = self.offerta()
        id_ord, id_res = (self.db.execute("SELECT id_tariffa FROM tariffe WHERE codice = ?", (c,)).fetchone()[0] for c in ("ORD", "RES"))
        limite = ADESSO + timedelta(days=GIORNI_PREVENDITA)
        corse = self.db.execute(
            f"""SELECT c.id_corsa, c.id_listino, c.id_configurazione, c.partenza_data, c.partenza_ora, t.id_tratta, t.id_porto_partenza
                FROM corse c JOIN tratte t ON t.id_tratta = c.id_tratta
                WHERE c.flag_sospeso = 0 AND t.id_porto_partenza IN {tuple(PORTI_PASSEGGERI)} AND t.id_porto_arrivo IN {tuple(PORTI_PASSEGGERI)}
                ORDER BY c.partenza_data, c.partenza_ora""").fetchall()
        corse = [c for c in corse if datetime.combine(date.fromisoformat(c[3]), time.fromisoformat(c[4])) <= limite]
        per_mese = defaultdict(int)
        for c in corse:
            per_mese[int(c[3][5:7])] += 1
        # passeggeri attesi per corsa: la quota mensile della calibrazione ripartita sulle corse del mese
        fattore = {m: self.cal["quota_per_mese"][str(m)] * len(corse) / n for m, n in per_mese.items()}
        mix = {int(m): {int(t): q for t, q in v.items() if int(t) in {PAX} | VEICOLI} for m, v in self.cal["mix_tipologie_per_mese"].items()}
        residenti: dict[int, list[int]] = defaultdict(list)  # veicoli ricorrenti dei residenti per tipologia
        for c in corse:
            id_corsa, id_lis, id_conf, pdata, pora, id_tratta, porto = c
            partenza = datetime.combine(date.fromisoformat(pdata), time.fromisoformat(pora))
            anno, mese = partenza.year, partenza.month
            sconto = PREZZI_2025 if anno == 2025 else 1.0
            attesi = self.passeggeri_medi * fattore[mese] * (1.25 if partenza.weekday() >= 5 else 1.0) * (0.93 if anno == 2025 else 1.0)
            if partenza > ADESSO:  # prevendita: solo una parte dei biglietti è già venduta
                attesi *= max(0.05, 1 - (partenza - ADESSO).days / GIORNI_PREVENDITA) * QUOTA_ONLINE * 2
            obiettivo = max(0, round(self.rnd.gauss(attesi, attesi * 0.35)))
            vendibili = {t: in_configurazione.get(id_conf, set()) & set(listino.get((id_lis, t), {})) for t in (id_ord, id_res)}
            per_tipo: dict[int, list[int]] = defaultdict(list)
            for b in vendibili[id_ord]:
                per_tipo[tipo_biglietto.get(b, 0)].append(b)
            tipi = [t for t in mix[mese] if per_tipo.get(t)]
            if PAX not in tipi:
                continue
            persone = 0
            while persone < obiettivo:
                tipo = self.rnd.choices(tipi, [mix[mese][t] for t in tipi])[0]
                residente = self.rnd.random() < QUOTA_RESIDENTI
                tariffa = id_res if residente and vendibili[id_res] else id_ord
                righe: list[tuple[int, int, int | None]] = []  # (id_biglietto, quantità, id_targa)
                id_cliente = None
                if tipo in VEICOLI:
                    candidati = [b for b in per_tipo[tipo] if b in vendibili[tariffa]] or per_tipo[tipo]
                    b = self.rnd.choice(candidati)
                    if tipo in (COMMERCIALE, FURGONE, BUS):
                        id_cliente = self.rnd.choice(clienti)
                    if residente and residenti[tipo] and self.rnd.random() < 0.8:
                        id_targa = self.rnd.choice(residenti[tipo])
                    else:
                        id_targa = self.targa(tipo, b, tariffa, residente, id_cliente)
                        if residente:
                            residenti[tipo].append(id_targa)
                    righe.append((b, 1, id_targa))
                    passeggeri = 1 if tipo in (COMMERCIALE, MOTO, BUS) else self.rnd.choice([1, 1, 2, 2, 3, 4])
                else:
                    passeggeri = self.rnd.choice([1, 1, 1, 2, 2, 3, 4])
                prezzi = listino[(id_lis, id_ord)] | listino[(id_lis, tariffa)]
                if ID_ADULTO not in prezzi or any(b not in prezzi for b, _, _ in righe):
                    continue
                adulti = max(1, passeggeri - self.rnd.choice([0, 0, 0, 1])) if ID_BAMBINO in prezzi else passeggeri
                righe.append((ID_ADULTO, adulti, None))
                if passeggeri > adulti:
                    righe.append((ID_BAMBINO, passeggeri - adulti, None))
                persone += passeggeri
                online = self.rnd.random() < QUOTA_ONLINE
                quando = partenza - (timedelta(days=self.rnd.randint(1, 20), hours=self.rnd.randint(0, 12)) if online
                                     else timedelta(minutes=self.rnd.randint(15, 180)))
                if quando > ADESSO:
                    continue
                self.vendita(id_corsa, id_tratta, anno, POSTAZIONE_WEB if online else POSTAZIONE_PORTO[porto], quando, partenza, righe, prezzi,
                             sconto, ONLINE if online else self.rnd.choices(*zip(*MODALITA_SPORTELLO))[0], id_cliente)

    def vendita(self, id_corsa: int, id_tratta: int, anno: int, postazione: str, quando: datetime, partenza: datetime,
                righe: list[tuple[int, int, int | None]], prezzi: dict[int, tuple[int, float]], sconto: float, modalita: int,
                id_cliente: int | None, annullabile: bool = True) -> int:
        if not hasattr(self, "_tipi"):
            self._tipi = dict(self.db.execute("SELECT id_biglietto, id_tipologia_passeggero FROM biglietti"))
        tipo_biglietto = self._tipi
        partita = partenza <= ADESSO
        numero = self.numero(anno, postazione)
        ts = quando.isoformat(sep=" ", timespec="seconds")
        id_mov = self.inserisci("movimenti_biglietti", {"data": ts, "created_at": ts, "id_cliente": id_cliente, "stato": 0, "numero": numero,
                                                        "id_vettore_andata": 1, "checkin": int(partita), "flag_ristampa": 0})
        totale = 0.0
        for i, (b, qta, id_targa) in enumerate(righe, 1):
            id_log, prezzo = prezzi[b]
            prezzo = round(prezzo * sconto * 2) / 2
            checkin = int(partita and self.rnd.random() > QUOTA_NO_SHOW)
            self.inserisci("movimenti_biglietti_dettagli", {
                "id_movimento": id_mov, "id_corsa": id_corsa, "id_log": id_log, "quantita": qta, "flag_ar": "A", "id_riga": i, "id_gruppo": i,
                "prezzo": prezzo, "id_targa": id_targa, "id_iva": IVA_PER_TIPOLOGIA.get(tipo_biglietto.get(b, 0), IVA_DEFAULT),
                "numero": numero if i == 1 else f"{numero}-{i}", "id_causale": CAUSALE_VENDITA, "checkin": checkin, "created_at": ts})
            totale += prezzo * qta
        self.inserisci("movimenti_biglietti_pagamenti", {"id_movimento": id_mov, "data": ts, "prezzo": round(totale, 2), "id_modalita": modalita,
                                                         "id_cliente": id_cliente, "stato": 0, "created_at": ts})
        if annullabile and self.rnd.random() < QUOTA_ANNULLATE:
            self.annulla(id_mov, quando + (partenza - quando) * self.rnd.random())
        return id_mov

    def annulla(self, id_mov: int, quando: datetime) -> None:
        """Storno contabile come nel gestionale di riferimento: movimento collegato con righe a quantità negativa e pagamento
        negativo; le righe originali restano e puntano allo storno. Il biglietto annullato non viene imbarcato."""
        if quando > ADESSO:
            return
        ts = quando.isoformat(sep=" ", timespec="seconds")
        m = self.db.execute("SELECT id_cliente FROM movimenti_biglietti WHERE id_movimento = ?", (id_mov,)).fetchone()
        id_storno = self.inserisci("movimenti_biglietti", {"data": ts, "created_at": ts, "id_cliente": m[0], "stato": 0, "id_movimento_master": id_mov,
                                                           "id_vettore_andata": 1, "checkin": 0, "flag_ristampa": 0})
        righe = self.db.execute("SELECT id_dettaglio, id_corsa, id_log, quantita, prezzo, id_targa, id_iva, id_riga FROM movimenti_biglietti_dettagli "
                                "WHERE id_movimento = ?", (id_mov,)).fetchall()
        for id_det, id_corsa, id_log, qta, prezzo, id_targa, id_iva, id_riga in righe:
            id_nuovo = self.inserisci("movimenti_biglietti_dettagli", {
                "id_movimento": id_storno, "id_corsa": id_corsa, "id_log": id_log, "quantita": -qta, "flag_ar": "A", "id_riga": id_riga,
                "id_gruppo": id_riga, "prezzo": prezzo, "id_targa": id_targa, "id_iva": id_iva, "id_causale": CAUSALE_ANNULLAMENTO, "checkin": 0,
                "created_at": ts})
            self.db.execute("UPDATE movimenti_biglietti_dettagli SET id_dettaglio_slave = ?, checkin = 0 WHERE id_dettaglio = ?", (id_nuovo, id_det))
        p = self.db.execute("SELECT prezzo, id_modalita FROM movimenti_biglietti_pagamenti WHERE id_movimento = ?", (id_mov,)).fetchone()
        self.inserisci("movimenti_biglietti_pagamenti", {"id_movimento": id_storno, "data": ts, "prezzo": -p[0], "id_modalita": p[1],
                                                         "id_cliente": m[0], "stato": 0, "created_at": ts})
        self.db.execute("UPDATE movimenti_biglietti SET checkin = 0 WHERE id_movimento = ?", (id_mov,))

    def targhe_dimostrative(self, clienti: list[int]) -> None:
        """Targhe fisse usate dagli scenari, con vendite coerenti con l'offerta della corsa."""
        id_ord, id_res = (self.db.execute("SELECT id_tariffa FROM tariffe WHERE codice = ?", (c,)).fetchone()[0] for c in ("ORD", "RES"))
        tipo_biglietto, listino, in_configurazione = self.offerta()

        def corsa(data: str, ora: str, tratta: str) -> tuple:
            return self.db.execute("SELECT c.id_corsa, c.id_listino, c.id_configurazione, c.partenza_data, c.partenza_ora, t.id_tratta, "
                                   "t.id_porto_partenza FROM corse c JOIN tratte t ON t.id_tratta = c.id_tratta WHERE c.partenza_data = ? "
                                   "AND c.partenza_ora = ? AND t.codice = ?", (data, ora, tratta)).fetchone()

        def biglietto(c: tuple, tipo: int, tariffa: int) -> int:
            return min(b for b in in_configurazione[c[2]] & set(listino[(c[1], tariffa)]) if tipo_biglietto.get(b) == tipo)

        def vendi(c: tuple, righe: list, tariffa: int, id_cliente: int | None, postazione: str | None = None) -> None:
            partenza = datetime.combine(date.fromisoformat(c[3]), time.fromisoformat(c[4]))
            self.vendita(c[0], c[5], partenza.year, postazione or POSTAZIONE_PORTO[c[6]], partenza - timedelta(minutes=50), partenza, righe,
                         listino[(c[1], id_ord)] | listino[(c[1], tariffa)], 1.0, CARTA, id_cliente, annullabile=False)

        c = corsa("2026-08-15", "08:10", "ISCPOZ")
        auto = self.targa(AUTO, biglietto(c, AUTO, id_ord), id_ord, False, None, "AA123BB")
        vendi(c, [(biglietto(c, AUTO, id_ord), 1, auto), (ID_ADULTO, 2, None)], id_ord, None)
        ritorno = corsa("2026-08-22", "15:00", "POZISC") or corsa("2026-08-22", "16:30", "POZISC")
        if ritorno:
            vendi(ritorno, [(biglietto(ritorno, AUTO, id_ord), 1, auto), (ID_ADULTO, 2, None)], id_ord, None)
        cliente = clienti[0]
        id_t = None
        for data in ("2026-11-02", "2026-11-09", "2026-11-16", "2026-11-23"):
            for ora, tratta in (("06:20", "CASPOZ"), ("08:15", "POZCAS"), ("10:10", "CASPOZ"), ("12:00", "POZCAS")):
                c = corsa(data, ora, tratta)
                commerciali = [x for x in in_configurazione[c[2]] & set(listino[(c[1], id_ord)]) if tipo_biglietto.get(x) == COMMERCIALE] if c else []
                if commerciali:
                    b = min(commerciali)
                    id_t = id_t or self.targa(COMMERCIALE, b, id_res, True, cliente, "BB333FF")
                    vendi(c, [(b, 1, id_t), (ID_ADULTO, 1, None)], id_res, cliente)
                    break
        if id_t is None:
            self.targa(COMMERCIALE, min(b for b, t in tipo_biglietto.items() if t == COMMERCIALE), id_res, True, cliente, "BB333FF")


def costruisci(percorso: Path = DB_BIGLIETTERIA, passeggeri_medi: float = 18, clienti: int = 150, seme: int = 42) -> Path:
    percorso.parent.mkdir(parents=True, exist_ok=True)
    percorso.unlink(missing_ok=True)
    db = sqlite3.connect(percorso)
    db.executescript(SCHEMA.read_text(encoding="utf-8"))
    g = Generatore(db, seme, passeggeri_medi)
    g.carica_riferimento()
    g.genera_prezzi()
    ids = g.genera_clienti(clienti)
    g.genera_vendite(ids)
    g.targhe_dimostrative(ids)
    db.commit()
    db.execute("VACUUM")
    db.close()
    return percorso


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--db", default=str(DB_BIGLIETTERIA))
    ap.add_argument("--passeggeri-medi", type=float, default=18, help="passeggeri medi per corsa sull'anno (dimostrativo)")
    ap.add_argument("--seme", type=int, default=42)
    a = ap.parse_args()
    p = costruisci(Path(a.db), a.passeggeri_medi, seme=a.seme)
    db = sqlite3.connect(p)
    for t in ("corse", "clienti", "targhe", "movimenti_biglietti", "movimenti_biglietti_dettagli", "movimenti_biglietti_pagamenti"):
        print(f"{t:32} {db.execute(f'SELECT COUNT(*) FROM {t}').fetchone()[0]:>8}")
    print(f"{'di cui storni':32} {db.execute('SELECT COUNT(*) FROM movimenti_biglietti WHERE id_movimento_master IS NOT NULL').fetchone()[0]:>8}")


if __name__ == "__main__":
    main()
