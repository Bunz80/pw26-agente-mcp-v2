import json
import sqlite3
from datetime import datetime
from pathlib import Path

import pytest

from pw26.erp.servizi import Erp, ErroreDominio, intervallo, notturne


@pytest.fixture
def e(db_erp: Path) -> Erp:
    return Erp(db_erp)


def test_sinistri_per_periodo_comprendono_data_evento(e: Erp) -> None:
    r = e.cerca_sinistri("2026-08-15", "2026-08-15")
    s = next(s for s in r.sinistri if s.targa == "AA123BB")
    assert s.data_evento == "2026-08-15" and s.data_protocollo == "2026-08-17" and s.nave.codice == "ETT" and s.biglietto is None
    assert "protocollati o avvenuti" in r.criterio
    with pytest.raises(ErroreDominio, match="almeno un criterio"):
        e.cerca_sinistri()


def test_sinistri_per_targa_nave_e_stato(e: Erp) -> None:
    assert [s.protocollo for s in e.cerca_sinistri(targa="aa 123 bb").sinistri] == [e.cerca_sinistri(targa="AA123BB").sinistri[0].protocollo]
    assert all(s.nave.codice == "ETT" for s in e.cerca_sinistri(nave="M/N Etta").sinistri)
    assert all(s.stato == "aperto" for s in e.cerca_sinistri(stato="Aperto").sinistri)


def test_registra_sinistro_numerazione_progressiva(e: Erp, db_erp: Path) -> None:
    with sqlite3.connect(db_erp) as c:
        ultimo = c.execute("SELECT MAX(progressive) FROM protocols WHERE year = 2026").fetchone()[0]
    s1 = e.registra_sinistro("2026-11-20", "Luisa", "infortunio", "Caduta sulla scala", "Anna Bianchi", luogo="scala interna")
    s2 = e.registra_sinistro("2026-11-21", "ETT", "Autovettura", "Graffio", "Mario Rossi", targa="ab 123 cd")
    assert s1.protocollo == f"SN-2026-{ultimo + 1:03d}" and s2.protocollo == f"SN-2026-{ultimo + 2:03d}"
    assert s1.tipo == "Infortunio" and s1.nave.codice == "LUI" and s1.stato == "aperto" and s2.targa == "AB123CD"


def test_registra_sinistro_validazioni(e: Erp) -> None:
    casi = [(("2026-12-20", "Etta", "Autovettura", "x", "y", "AB123CD"), "futuro"),
            (("2026-11-20", "Titanic", "Autovettura", "x", "y", "AB123CD"), "sconosciuta"),
            (("2026-11-20", "Etta", "Nave", "x", "y", "AB123CD"), "Valori ammessi"),
            (("2026-11-20", "Etta", "Autovettura", "x", "y"), "serve la targa"),
            (("2026-11-20", "Etta", "Autovettura", "x", "y", "AB12"), "formato atteso"),
            (("2026-08-15", "Etta", "Autovettura", "x", "y", "AA123BB"), "Esiste già")]
    for args, msg in casi:
        with pytest.raises(ErroreDominio, match=msg):
            e.registra_sinistro(*args)


def test_collega_biglietto_non_sovrascrive(e: Erp) -> None:
    codice = e.cerca_sinistri(targa="AA123BB").sinistri[0].protocollo
    assert e.collega_biglietto(codice, "gl26020000001").biglietto == "GL26020000001"
    for numero, msg in (("GL26020000001", "già collegato"), ("GL26020000002", "non viene sostituito"), ("123", "non valido")):
        with pytest.raises(ErroreDominio, match=msg):
            e.collega_biglietto(codice, numero)
    with pytest.raises(ErroreDominio, match="non trovato"):
        e.collega_biglietto("SN-2020-999", "GL26020000003")


def test_sola_lettura(db_erp: Path) -> None:
    with pytest.raises(sqlite3.OperationalError, match="readonly"):
        Erp(db_erp, sola_lettura=True).registra_sinistro("2026-11-20", "Etta", "Infortunio", "x", "y")


def test_equipaggio_della_nave(e: Erp) -> None:
    q = e.equipaggio("Etta", "2026-08-15")
    mansioni = [t.mansione for t in q.in_servizio]
    assert q.nave.codice == "ETT" and mansioni.count("Comandante") >= 1 and mansioni.count("Marinaio") >= 3
    assert all(t.durata and " h " in t.durata for t in q.in_servizio)
    with pytest.raises(ErroreDominio, match="Nessun turno"):
        e.equipaggio("Etta", "2024-01-01")


def test_ore_notturne_e_turno_oltre_mezzanotte() -> None:
    a, b = intervallo(datetime(2026, 8, 1).date(), "21:00", "07:00")
    assert b.day == 2 and notturne(a, b) == 8.0
    a, b = intervallo(datetime(2026, 8, 1).date(), "03:45", "14:00")
    assert notturne(a, b) == 2.25


def test_costo_di_un_turno_dalle_voci_del_contratto(e: Erp, db_erp: Path) -> None:
    with sqlite3.connect(db_erp) as c:
        c.row_factory = sqlite3.Row
        t = c.execute("""SELECT ws.*, a.threshold_daily_hours AS soglia FROM work_shifts ws JOIN agreements a ON a.id = ws.agreement_id
                         JOIN work_codes wc ON wc.id = ws.work_code_id WHERE wc.code = 'LAV' AND ws.time_duration > 9
                         AND ws.time_start < '06:00' ORDER BY ws.id LIMIT 1""").fetchone()
        voci = dict(c.execute("SELECT type, amount FROM agreement_salaries WHERE agreement_id = ?", (t["agreement_id"],)).fetchall())
        c.execute("DELETE FROM work_shifts WHERE work_unit_id = ? AND shift_date = ? AND id <> ?", (t["work_unit_id"], t["shift_date"], t["id"]))
    a, b = intervallo(datetime.fromisoformat(t["shift_date"]).date(), t["time_start"], t["time_end"])
    ore = round((b - a).total_seconds() / 3600, 2)
    atteso = (t["soglia"] * voci["base"] + (ore - t["soglia"]) * voci["overtime"] + notturne(a, b) * voci["night_shift"] + voci["meal_voucher"])
    r = e.costo_personale(t["shift_date"], t["shift_date"], e.navi.da_unita_erp(t["work_unit_id"]).codice, "mansione")
    assert r.costo == pytest.approx(atteso, abs=0.02) and r.dettaglio[0].ore_straordinarie == pytest.approx(ore - t["soglia"], abs=0.01)


def test_costo_personale_unita_e_raggruppamenti(e: Erp) -> None:
    tutto = e.costo_personale("2026-08-01", "2026-08-31")
    navi = e.costo_personale("2026-08-01", "2026-08-31", "navi")
    assert navi.costo < tutto.costo and any(v.voce.startswith("Biglietteria") for v in tutto.dettaglio)
    assert [v.voce for v in e.costo_personale("2026-01-01", "2026-03-31", "Etta", "mese").dettaglio] == ["2026-01", "2026-02", "2026-03"]
    with pytest.raises(ErroreDominio, match="Unità"):
        e.costo_personale("2026-08-01", "2026-08-31", "Marte")


def test_acquisti_per_nave_comprendono_tutti_i_magazzini(e: Erp, db_erp: Path) -> None:
    r = e.acquisti("2025-01-01", "2026-11-27", "Etta", "mese")
    magazzini = e.navi.risolvi("ETT").magazzini
    with sqlite3.connect(db_erp) as c:
        atteso = c.execute(f"SELECT SUM(subtotal_taxable) FROM orders WHERE status NOT IN ('cancelled','deleted','draft','rejected') "
                           f"AND warehouse_id IN ({','.join(map(str, magazzini))})").fetchone()[0]
    assert len(magazzini) == 2 and r.imponibile == pytest.approx(atteso, abs=0.01) and r.totale == pytest.approx(r.imponibile + r.iva, abs=0.01)
    per_nave = e.acquisti("2025-01-01", "2026-11-27", raggruppa_per="nave")
    assert any(v.voce == "ETT Etta" and v.imponibile == pytest.approx(atteso, abs=0.01) for v in per_nave.dettaglio)


def test_dati_sintetici_coerenti_tra_i_sistemi(db_erp: Path, db_biglietteria: Path) -> None:
    """Le navi hanno equipaggio solo nei giorni con corse; i sinistri citano navi dell'anagrafica comune."""
    with sqlite3.connect(db_erp) as c:
        giorni = {r[0] for r in c.execute("SELECT DISTINCT shift_date FROM work_shifts WHERE work_unit_id = 101")}
        luoghi = [json.loads(r[0])["luogo"] for r in c.execute("SELECT custom_fields FROM protocols")]
    with sqlite3.connect(db_biglietteria) as c:
        corse = {r[0] for r in c.execute("SELECT DISTINCT c.partenza_data FROM corse c JOIN navi_configurazioni n ON n.id_configurazione = "
                                         "c.id_configurazione WHERE n.id_nave = 29 AND c.flag_sospeso = 0")}
    assert giorni and giorni <= corse
    from pw26.integrazione.raccordo import raccordo
    assert all(raccordo().cerca_nel_testo(x) for x in luoghi)
