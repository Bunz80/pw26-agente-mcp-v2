"""Costruisce la base dati SQLite dell'ERP di "Golfo Linee Marittime" (v2).

Tutti i dati sono sintetici (Faker, seme fisso): persone, uffici, fornitori, sinistri e ordini. Navi e magazzini vengono
dall'anagrafica comune (data/raccordo). Struttura, causali (LAV, STR, FER...) e regole di numerazione e di calcolo ricalcano
un ERP aziendale reale; costi orari, maggiorazioni e quantità sono dimostrativi.

Coerenza con la biglietteria (che va generata prima): una nave ha turni di equipaggio solo nei giorni in cui ha corse, dalla
prima partenza meno 45 minuti all'ultimo arrivo più 30; i sinistri dei veicoli riguardano in gran parte viaggi realmente
venduti, con una quota di richieste per veicoli che quel giorno non risultano imbarcati (da verificare).

Uso:  uv run python -m pw26.erp.genera [--db data/erp.db] [--biglietteria data/biglietteria.db]
"""

from __future__ import annotations

import argparse
import json
import random
import sqlite3
from collections import defaultdict
from datetime import date, datetime, time, timedelta
from pathlib import Path

from faker import Faker

from pw26.config import ADESSO, DB_BIGLIETTERIA, DB_ERP, OGGI
from pw26.integrazione.raccordo import raccordo

SCHEMA = Path(__file__).with_name("schema.sql")
INIZIO = date(2025, 1, 1)
FINE_TURNI = date(2026, 12, 31)  # i turni sono pianificati anche per le settimane successive a "oggi"

# mansione: (codice, reparto, costo orario €/h, numero per turno di bordo); costi dimostrativi
MANSIONI_BORDO = {"Comandante": ("CMD", "coperta", 44.0, 1), "Primo ufficiale": ("UFF", "coperta", 34.0, 1),
                  "Direttore di macchina": ("DMC", "macchina", 41.0, 1), "Primo macchinista": ("MAC", "macchina", 31.0, 1),
                  "Nostromo": ("NOS", "coperta", 25.0, 1), "Marinaio": ("MAR", "coperta", 19.5, 3), "Cameriere di bordo": ("CAM", "hotel", 18.0, 1)}
MANSIONI_TERRA = {"Bigliettaio": ("BIG", "biglietteria", 20.0), "Impiegato amministrativo": ("IMP", "amministrazione", 22.0),
                  "Responsabile di ufficio": ("RES", "amministrazione", 30.0)}
UFFICI = [(201, "Biglietteria Pozzuoli", "B01", "biglietteria", 4), (202, "Biglietteria Ischia", "B02", "biglietteria", 4),
          (203, "Biglietteria Napoli", "B03", "biglietteria", 3), (211, "Amministrazione", "U01", "amministrazione", 4),
          (212, "Segreteria e sinistri", "U02", "amministrazione", 3)]
CAUSALI = [("LAV", "Lavoro ordinario", "work", "regular", 1, 0, 0), ("STR", "Straordinario", "overtime", "extra", 1, 1, 0),
           ("SRN", "Straordinario notturno", "overtime", "extra", 1, 1, 0), ("SRT", "Straordinario festivo", "overtime", "extra", 1, 1, 0),
           ("FES", "Festività", "work", "holiday", 1, 0, 0), ("RIP", "Riposo", "absence", "rest", 0, 0, 1),
           ("FER", "Ferie", "leave", "holiday", 1, 0, 1), ("MAL", "Malattia", "absence", "sick", 1, 0, 1),
           ("INF", "Infortunio", "absence", "injury", 1, 0, 1), ("PER", "Permesso", "absence", "permit", 1, 0, 1)]
QUOTA_ASSENZE = 0.04            # turni sostituiti per ferie o malattia: dimostrativo
EQUIPAGGI_PER_NAVE = 2          # due turni al giorno, ognuno con il suo equipaggio
SINISTRI_ANNUI = 45
QUOTA_SINISTRI_NON_IMBARCATI = 0.12
STATI_SINISTRO = ("aperto", "in istruttoria", "in trattativa", "transatto", "respinto", "chiuso")
EVENTI = {"Autovettura": ["Urto con altro veicolo in garage", "Danno alla carrozzeria durante l'imbarco", "Graffio da rampa di sbarco",
                          "Specchietto danneggiato in manovra"],
          "Autocarro": ["Danno al carico per rizzaggio", "Urto contro la paratia del garage", "Danno al cassone durante lo sbarco"],
          "Moto": ["Caduta della moto in garage", "Danno da cinghia di rizzaggio"],
          "Bus": ["Danno al paraurti in manovra"],
          "Infortunio": ["Caduta sulla scala passeggeri", "Scivolamento sul ponte bagnato", "Urto contro una porta tagliafuoco"]}
TIPO_PER_CATEGORIA = {2: "Autovettura", 11: "Autocarro", 34: "Autocarro", 26: "Moto", 14: "Bus", 37: "Autovettura"}
ARTICOLI = {  # categoria: [(articolo, unità, prezzo medio, aliquota)]
    "ricambi": [("Filtro olio motore principale", "pz", 85.0, 22), ("Girante pompa acqua mare", "pz", 240.0, 22), ("Cinghia alternatore", "pz", 45.0, 22),
                ("Kit guarnizioni testata", "kit", 390.0, 22), ("Iniettore gasolio", "pz", 610.0, 22)],
    "consumo": [("Olio lubrificante SAE 40", "lt", 4.2, 22), ("Grasso al litio", "kg", 9.5, 22), ("Stracci industriali", "kg", 3.1, 22),
                ("Vernice antivegetativa", "lt", 28.0, 22)],
    "pulizia": [("Detergente sgrassante", "lt", 3.4, 22), ("Sacchi rifiuti 120 lt", "cf", 12.0, 22), ("Carta asciugamani", "cf", 21.0, 22)],
    "sicurezza": [("Giubbotto di salvataggio adulto", "pz", 38.0, 22), ("Estintore a polvere 6 kg", "pz", 46.0, 22), ("Guanti antitaglio", "paia", 6.5, 22),
                  ("Cassetta di pronto soccorso", "pz", 55.0, 22)],
    "cambusa": [("Acqua minerale 0,5 lt", "cf", 4.8, 10), ("Caffè in grani", "kg", 16.0, 10), ("Bibite in lattina", "cf", 14.0, 10),
                ("Panini confezionati", "pz", 1.6, 10)],
}
STATI_ORDINE = (("completed", 0.62), ("delivered", 0.18), ("partially_received", 0.06), ("sent_to_supplier", 0.05), ("approved", 0.04),
                ("cancelled", 0.05))


class Generatore:
    def __init__(self, db: sqlite3.Connection, biglietteria: sqlite3.Connection, seme: int) -> None:
        self.db, self.big = db, biglietteria
        self.rnd = random.Random(seme)
        self.fake = Faker("it_IT")
        Faker.seed(seme)
        self.navi = raccordo()

    def ins(self, tabella: str, riga: dict[str, object]) -> int:
        return self.db.execute(f"INSERT INTO {tabella} ({', '.join(riga)}) VALUES ({', '.join('?' * len(riga))})", list(riga.values())).lastrowid

    def persona(self) -> int:
        nome, cognome = self.fake.first_name(), self.fake.last_name()
        slug = "".join(c for c in f"{nome}.{cognome}".lower() if c.isalnum() or c == ".")
        return self.ins("users", {"first_name": nome, "last_name": cognome, "email": f"{slug}{self.rnd.randint(1, 99)}@esempio.test"})

    # --- anagrafiche, contratti --------------------------------------------------------------------------------------
    def anagrafiche(self) -> None:
        self.ins("work_units", {"id": 100, "name": "Navi sociali", "code": "NAVI", "description": "Flotta"})
        for v in self.navi.voci:
            self.ins("work_units", {"id": v.erp_id_unita, "name": v.erp_nome, "code": v.erp_codice, "parent_id": 100})
        self.ins("work_units", {"id": 200, "name": "Sedi di terra", "code": "TERRA"})
        for id_, nome, codice, _, _ in UFFICI:
            self.ins("work_units", {"id": id_, "name": nome, "code": codice, "parent_id": 200})
        for v in self.navi.voci:
            for i, wid in enumerate(v.magazzini):
                self.ins("warehouses", {"id": wid, "name": f"Magazzino {v.erp_nome}" + (f" ({i + 1})" if i else ""),
                                        "code": f"MAG-{v.codice}" + (f"-{i + 1}" if i else ""), "work_unit_id": v.erp_id_unita if i == 0 else None})
        for wid, nome, codice in ((301, "Deposito centrale", "MAG-DEP"), (302, "Deposito porto di Napoli", "MAG-NAP")):
            self.ins("warehouses", {"id": wid, "name": nome, "code": codice})
        for c in CAUSALI:
            self.ins("work_codes", dict(zip(("code", "name", "category", "type", "is_paid", "is_overtime", "is_absence"), c)))
        self.mansioni: dict[str, int] = {}
        for nome, (codice, reparto, *_) in {**MANSIONI_BORDO, **MANSIONI_TERRA}.items():
            self.mansioni[nome] = self.ins("qualifications", {"name": nome, "code": codice, "department": reparto})
        self.ins("protocol_settings", {"id": 1, "section": "Sinistri", "code": "SN", "index_type": "annual"})
        self.ins("protocol_settings", {"id": 2, "section": "Segreteria", "code": "SG", "index_type": "annual"})

    def contratto(self, id_user: int, mansione: str, costo: float, unita: list[int], soglia: float = 8.0) -> int:
        inizio = self.fake.date_between(date(2012, 1, 1), date(2024, 12, 31))
        id_ag = self.ins("agreements", {"user_id": id_user, "qualification_id": self.mansioni[mansione], "date_start": inizio.isoformat(),
                                        "mode": "by_shift", "threshold_daily_hours": soglia, "weekly_hours_total": 40, "is_part_time": 0,
                                        "overtime_enabled": 1, "created_at": f"{inizio.isoformat()} 09:00:00"})
        costo = round(costo * self.rnd.uniform(0.95, 1.08), 2)
        for tipo, importo, nota in (("base", costo, "costo orario aziendale €/h"), ("overtime", round(costo * 1.3, 2), "costo orario straordinario €/h"),
                                    ("night_shift", round(costo * 0.10, 2), "maggiorazione per ora notturna (22-6) €/h"),
                                    ("holiday_pay", round(costo * 0.30, 2), "maggiorazione per ora festiva €/h"),
                                    ("meal_voucher", 8.0, "buono pasto € per turno di almeno 6 ore")):
            self.ins("agreement_salaries", {"agreement_id": id_ag, "type": tipo, "amount": importo, "notes": nota})
        for u in unita:
            self.ins("agreement_work_units", {"agreement_id": id_ag, "work_unit_id": u})
        return id_ag

    # --- turni -------------------------------------------------------------------------------------------------------
    def giornate_navi(self) -> dict[tuple[int, date], tuple[datetime, datetime]]:
        """Per nave e giorno: inizio e fine servizio ricavati dalle corse della biglietteria."""
        giornate: dict[tuple[int, date], list[datetime]] = defaultdict(list)
        for id_nave, pdata, pora, durata in self.big.execute(
                """SELECT nc.id_nave, c.partenza_data, c.partenza_ora, COALESCE(MAX(tn.tempo_percorrenza), 60)
                   FROM corse c JOIN navi_configurazioni nc ON nc.id_configurazione = c.id_configurazione
                   LEFT JOIN tratte_navi tn ON tn.id_tratta = c.id_tratta AND tn.id_nave = nc.id_nave
                   WHERE c.flag_sospeso = 0 AND c.deleted_at IS NULL GROUP BY c.id_corsa"""):
            g = date.fromisoformat(pdata)
            v = self.navi.da_biglietteria(id_nave, g)
            if v is None or not (INIZIO <= g <= FINE_TURNI):
                continue
            partenza = datetime.combine(g, time.fromisoformat(pora))
            giornate[(v.erp_id_unita, g)] += [partenza, partenza + timedelta(minutes=durata)]
        return {k: (min(x) - timedelta(minutes=45), max(x) + timedelta(minutes=30)) for k, x in giornate.items()}

    def turni(self) -> None:
        codici = dict(self.db.execute("SELECT code, id FROM work_codes"))
        giornate = self.giornate_navi()
        unita_navi = sorted({u for u, _ in giornate})
        festivi = {date(a, m, g) for a in (2025, 2026) for m, g in ((1, 1), (1, 6), (4, 25), (5, 1), (6, 2), (8, 15), (11, 1), (12, 8), (12, 25), (12, 26))}
        festivi |= {date(2025, 4, 21), date(2026, 4, 6)}  # lunedì dell'Angelo
        # equipaggi: per ogni nave e turno (A mattina, B pomeriggio) un gruppo fisso di persone, più riserve condivise
        equipaggi: dict[tuple[int, int], list[tuple[str, int, int]]] = {}
        for u in unita_navi:
            for squadra in range(EQUIPAGGI_PER_NAVE):
                membri = []
                for mansione, (_, _, costo, quanti) in MANSIONI_BORDO.items():
                    for _ in range(quanti):
                        p = self.persona()
                        membri.append((mansione, p, self.contratto(p, mansione, costo, [u])))
                equipaggi[(u, squadra)] = membri
        riserve: dict[str, list[tuple[int, int]]] = defaultdict(list)
        for mansione, (_, _, costo, quanti) in MANSIONI_BORDO.items():
            for _ in range(max(2, quanti * 2)):
                p = self.persona()
                riserve[mansione].append((p, self.contratto(p, mansione, costo, unita_navi)))
        righe = []
        for (u, g), (inizio, fine) in sorted(giornate.items()):
            durata = (fine - inizio).total_seconds() / 3600
            fasce = [(inizio, fine)] if durata <= 12 else [(inizio, inizio + (fine - inizio) / 2), (inizio + (fine - inizio) / 2, fine)]
            for squadra, (a, b) in enumerate(fasce):
                for mansione, p, ag in equipaggi[(u, squadra % EQUIPAGGI_PER_NAVE)]:
                    if self.rnd.random() < QUOTA_ASSENZE:  # assenza registrata e sostituzione con una riserva
                        righe.append((p, ag, g, u, codici[self.rnd.choice(["FER", "FER", "MAL", "PER"])], None, None, None, g <= OGGI))
                        p, ag = self.rnd.choice(riserve[mansione])
                    codice = "FES" if g in festivi else "LAV"
                    ore = round((b - a).total_seconds() / 3600, 2)
                    righe.append((p, ag, g, u, codici[codice], a.strftime("%H:%M"), b.strftime("%H:%M"), ore, g <= OGGI))
        for id_, _, _, reparto, quanti in UFFICI:  # sedi di terra: giorni feriali (biglietterie anche il sabato)
            persone = [(m, self.persona()) for m in (["Bigliettaio"] * quanti if reparto == "biglietteria"
                                                     else ["Responsabile di ufficio"] + ["Impiegato amministrativo"] * (quanti - 1))]
            persone = [(m, p, self.contratto(p, m, MANSIONI_TERRA[m][2], [id_])) for m, p in persone]
            g = INIZIO
            while g <= FINE_TURNI:
                if g.weekday() < (6 if reparto == "biglietteria" else 5) and g not in festivi:
                    for i, (m, p, ag) in enumerate(persone):
                        a, b = ((time(6, 0), time(13, 30)) if i % 2 == 0 else (time(13, 0), time(20, 30))) if reparto == "biglietteria" else (time(8, 30), time(17, 0))
                        ore = 7.5 if reparto == "biglietteria" else 8.5
                        righe.append((p, ag, g, id_, codici["LAV"], a.strftime("%H:%M"), b.strftime("%H:%M"), ore, g <= OGGI))
                g += timedelta(days=1)
        self.db.executemany("INSERT INTO work_shifts (user_id, agreement_id, shift_date, work_unit_id, work_code_id, time_start, time_end, "
                            "time_duration, is_confirmed, created_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, '2025-01-01 00:00:00')",
                            [(p, ag, g.isoformat(), u, c, a, b, o, int(conf)) for p, ag, g, u, c, a, b, o, conf in righe])

    # --- protocollo dei sinistri ---------------------------------------------------------------------------------------
    def numero_protocollo(self, anno: int) -> tuple[str, int]:
        r = self.db.execute("SELECT last FROM sequential_numbers WHERE key = 'SN' AND year = ?", (anno,)).fetchone()
        n = (r[0] if r else 0) + 1
        self.db.execute("INSERT INTO sequential_numbers (key, year, last) VALUES ('SN', ?, ?) ON CONFLICT (key, year) DO UPDATE SET last = excluded.last",
                        (anno, n))
        return f"SN-{anno}-{n:03d}", n

    def sinistri(self) -> None:
        viaggi = self.big.execute(
            """SELECT tg.targa, b.id_tipologia_passeggero, c.partenza_data, c.partenza_ora, nc.id_nave, d.numero
               FROM movimenti_biglietti_dettagli d JOIN targhe tg ON tg.id_targa = d.id_targa
               JOIN listini_dettaglio ld ON ld.id_log = d.id_log JOIN biglietti b ON b.id_biglietto = ld.id_biglietto
               JOIN corse c ON c.id_corsa = d.id_corsa JOIN navi_configurazioni nc ON nc.id_configurazione = c.id_configurazione
               WHERE d.checkin = 1 AND d.id_causale = 1 AND c.partenza_data < ?""", (OGGI.isoformat(),)).fetchall()
        eventi = []
        for anno in (2025, 2026):
            candidati = [v for v in viaggi if v[2].startswith(str(anno))]
            for v in self.rnd.sample(candidati, SINISTRI_ANNUI if anno == 2025 else round(SINISTRI_ANNUI * 10.5 / 12)):
                eventi.append(("veicolo", v))
            for _ in range(6):  # infortuni di passeggeri
                eventi.append(("infortunio", self.rnd.choice(candidati)))
        # sinistro dimostrativo: la targa AA123BB del 15/08/2026, protocollato due giorni dopo, senza biglietto collegato
        dimostrativo = next((v for v in viaggi if v[0] == "AA123BB" and v[2] == "2026-08-15"), None)
        righe = []
        for genere, (targa, tipo_big, pdata, pora, id_nave, numero) in eventi:
            giorno = date.fromisoformat(pdata)
            voce = self.navi.da_biglietteria(id_nave, giorno)
            if voce is None:
                continue
            tipo = "Infortunio" if genere == "infortunio" else TIPO_PER_CATEGORIA.get(tipo_big, "Autovettura")
            non_imbarcato = genere == "veicolo" and self.rnd.random() < QUOTA_SINISTRI_NON_IMBARCATI
            if non_imbarcato:  # la data indicata dal cliente non corrisponde a un imbarco della targa
                giorno += timedelta(days=self.rnd.choice([-3, -2, 2, 4]))
            righe.append((giorno, voce, tipo, None if genere == "infortunio" else targa, None if non_imbarcato or self.rnd.random() < 0.5 else numero))
        if dimostrativo:
            voce = self.navi.da_biglietteria(dimostrativo[4], date(2026, 8, 15))
            righe.append((date(2026, 8, 15), voce, "Autovettura", "AA123BB", None))
        righe.sort(key=lambda r: r[0])
        for giorno, voce, tipo, targa, biglietto in righe:
            protocollato = datetime.combine(giorno + timedelta(days=self.rnd.randint(1, 20) if targa != "AA123BB" else 2),
                                            time(self.rnd.randint(9, 16), self.rnd.randint(0, 59)))
            if protocollato > ADESSO:
                continue
            codice, prog = self.numero_protocollo(protocollato.year)
            eta = (ADESSO - protocollato).days
            stato = "aperto" if eta < 20 else self.rnd.choice(STATI_SINISTRO[1:] if eta < 120 else STATI_SINISTRO[3:])
            valore = round(self.rnd.uniform(150, 2500) if tipo != "Infortunio" else self.rnd.uniform(500, 8000), -1)
            luogo = self.rnd.choice(["garage", "rampa di poppa", "ponte passeggeri", "scala interna"] if tipo == "Infortunio" else ["garage", "rampa di poppa", "garage inferiore"])
            campi = {"utente": self.fake.name(), "evento": self.rnd.choice(EVENTI[tipo]), "data_evento": giorno.isoformat(),
                     "luogo": f"{luogo} {self.rnd.choice(['della', 'M/N', 'nave'])} {voce.nome}", "tipo": tipo, "targa": targa,
                     "biglietto": biglietto, "descrizione": "Segnalazione del cliente pervenuta via PEC.", "valore": valore,
                     "studio_legale": f"Studio legale {self.fake.last_name()}" if self.rnd.random() < 0.3 else None,
                     "status": stato, "esito": {"transatto": "favorevole con transazione", "respinto": "sfavorevole al richiedente",
                                                "chiuso": self.rnd.choice(["senza seguito", "favorevole con transazione"])}.get(stato)}
            if targa == "AA123BB":
                campi.update(evento="Danno alla carrozzeria durante l'imbarco", status="aperto", esito=None, studio_legale=None,
                             descrizione="Il cliente segnala un graffio sulla fiancata destra rilevato allo sbarco.")
            ts = protocollato.isoformat(sep=" ", timespec="seconds")
            self.ins("protocols", {"section": "Sinistri", "code": codice, "progressive": prog, "year": protocollato.year, "protocol_setting_id": 1,
                                   "custom_fields": json.dumps(campi, ensure_ascii=False), "created_by": "segreteria", "created_at": ts, "updated_at": ts})

    # --- acquisti ------------------------------------------------------------------------------------------------------
    def acquisti(self) -> None:
        fornitori: dict[str, list[int]] = defaultdict(list)
        for categoria in ARTICOLI:
            for _ in range(4):
                fornitori[categoria].append(self.ins("company_customers", {"name": self.fake.company(), "type": "supplier",
                                                                          "vat": self.fake.company_vat()[2:], "categories": json.dumps([categoria])}))
        magazzini = [(wid, v) for v in self.navi.voci for wid in v.magazzini]
        numeri: dict[int, int] = defaultdict(int)
        mese = date(2025, 1, 1)
        while mese <= OGGI:
            for wid, voce in magazzini:
                quanti = self.rnd.choice([0, 1, 1, 2, 3]) if len(voce.magazzini) == 1 else self.rnd.choice([0, 0, 1, 1, 2])
                for _ in range(quanti):
                    categoria = self.rnd.choice(list(ARTICOLI))
                    giorno = min(mese + timedelta(days=self.rnd.randint(0, 27)), OGGI)
                    numeri[giorno.year] += 1
                    stato = self.rnd.choices(*zip(*STATI_ORDINE))[0] if (OGGI - giorno).days > 30 else self.rnd.choice(["approved", "sent_to_supplier", "partially_received"])
                    id_ord = self.ins("orders", {"company_customer_id": self.rnd.choice(fornitori[categoria]), "year": giorno.year, "type": "purchase",
                                                 "number": numeri[giorno.year], "order_at": f"{giorno.isoformat()} 10:00:00", "status": stato,
                                                 "warehouse_id": wid, "created_at": f"{giorno.isoformat()} 10:00:00"})
                    imponibile = iva = 0.0
                    for nome, unita, prezzo, aliquota in self.rnd.sample(ARTICOLI[categoria], self.rnd.randint(1, len(ARTICOLI[categoria]))):
                        qta = float(self.rnd.choice([1, 2, 4, 6, 10, 20, 50]) if prezzo < 50 else self.rnd.choice([1, 1, 2, 4]))
                        pu = round(prezzo * self.rnd.uniform(0.9, 1.15), 2)
                        tax = round(qta * pu, 2)
                        vat = round(tax * aliquota / 100, 2)
                        ricevuta = qta if stato in ("completed", "delivered") else (round(qta / 2) if stato == "partially_received" else 0)
                        self.ins("order_details", {"order_id": id_ord, "name": nome, "code_supplier": f"ART{self.rnd.randint(1000, 9999)}", "quantity": qta,
                                                   "quantity_received": ricevuta, "unit": unita, "price_unit": pu, "tax": aliquota, "line_taxable": tax,
                                                   "line_vat": vat, "line_total": round(tax + vat, 2)})
                        imponibile += tax
                        iva += vat
                    self.db.execute("UPDATE orders SET subtotal_taxable = ?, subtotal_vat = ?, total_payable = ? WHERE id = ?",
                                    (round(imponibile, 2), round(iva, 2), round(imponibile + iva, 2), id_ord))
            mese = (mese.replace(day=28) + timedelta(days=4)).replace(day=1)


def costruisci(percorso: Path = DB_ERP, biglietteria: Path = DB_BIGLIETTERIA, seme: int = 7) -> Path:
    if not biglietteria.exists():
        raise SystemExit(f"Generare prima la biglietteria: {biglietteria} non esiste (uv run python -m pw26.biglietteria.genera).")
    percorso.parent.mkdir(parents=True, exist_ok=True)
    percorso.unlink(missing_ok=True)
    db = sqlite3.connect(percorso)
    db.executescript(SCHEMA.read_text(encoding="utf-8"))
    big = sqlite3.connect(f"file:{biglietteria.resolve()}?mode=ro", uri=True)
    g = Generatore(db, big, seme)
    g.anagrafiche()
    g.turni()
    g.sinistri()
    g.acquisti()
    db.commit()
    db.close()
    big.close()
    return percorso


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--db", default=str(DB_ERP))
    ap.add_argument("--biglietteria", default=str(DB_BIGLIETTERIA))
    ap.add_argument("--seme", type=int, default=7)
    a = ap.parse_args()
    p = costruisci(Path(a.db), Path(a.biglietteria), a.seme)
    db = sqlite3.connect(p)
    for t in ("work_units", "users", "agreements", "work_shifts", "protocols", "company_customers", "warehouses", "orders", "order_details"):
        print(f"{t:20} {db.execute(f'SELECT COUNT(*) FROM {t}').fetchone()[0]:>8}")


if __name__ == "__main__":
    main()
