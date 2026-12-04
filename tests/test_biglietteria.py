import sqlite3
from decimal import Decimal
from pathlib import Path

import pytest

from pw26.biglietteria.servizi import Biglietteria, ErroreDominio


@pytest.fixture
def b(db_biglietteria: Path) -> Biglietteria:
    return Biglietteria(db_biglietteria)


def test_veicolo_dimostrativo(b: Biglietteria) -> None:
    v = b.veicolo("aa 123 bb")
    assert v.targa == "AA123BB" and v.categoria == "auto" and v.tariffa.endswith("(ORD)") and not v.residente and v.viaggi == 2
    r = b.veicolo("BB333FF")
    assert r.categoria == "commerciali" and r.residente and r.tariffa == "Residente (RES)" and r.cliente


def test_targa_sconosciuta(b: Biglietteria) -> None:
    with pytest.raises(ErroreDominio, match="non presente"):
        b.veicolo("ZZ999ZZ")


def test_viaggi_con_biglietto_nave_comune_e_imbarco(b: Biglietteria) -> None:
    v = b.viaggi_veicolo("AA123BB", "2026-08-01", "2026-08-31").viaggi
    primo = v[0]
    assert primo.corsa.data == "2026-08-15" and primo.corsa.ora == "08:10" and primo.corsa.partenza == "Ischia"
    assert primo.corsa.nave.codice == "ETT" and primo.imbarcato and not primo.annullato
    assert primo.numero_biglietto.startswith("GL26") and len(primo.numero_biglietto) == 13
    with pytest.raises(ErroreDominio, match="precede"):
        b.viaggi_veicolo("AA123BB", "2026-08-31", "2026-08-01")


def test_imbarcati_corsa_e_ambiguita(b: Biglietteria) -> None:
    r = b.imbarcati_corsa("2026-08-15", "8.10")
    assert r.corsa.partenza == "Ischia" and r.corsa.partita
    assert r.persone_imbarcate <= r.persone_vendute and r.persone_imbarcate >= 2  # almeno i passeggeri dell'auto dimostrativa
    assert any(v.categoria == "auto" and v.imbarcati >= 1 for v in r.veicoli)
    with pytest.raises(ErroreDominio, match="indicare il porto"):
        b.imbarcati_corsa("2026-08-15", "13:30")
    assert b.imbarcati_corsa("2026-08-15", "13:30", "Procida").corsa.partenza == "Procida"
    with pytest.raises(ErroreDominio, match="Corse più vicine"):
        b.imbarcati_corsa("2026-08-15", "04:30")


def test_corsa_futura_non_ha_imbarcati(b: Biglietteria) -> None:
    r = b.imbarcati_corsa("2026-12-05", "08:10")
    assert not r.corsa.partita and r.persone_imbarcate == 0 and "prevendita" in r.nota


def test_incassi_uguali_alla_somma_dei_pagamenti(b: Biglietteria, db_biglietteria: Path) -> None:
    r = b.incassi("2026-08-01", "2026-08-31", raggruppa_per="categoria")
    with sqlite3.connect(db_biglietteria) as c:
        atteso = c.execute("SELECT SUM(prezzo) FROM movimenti_biglietti_pagamenti WHERE data >= '2026-08-01' AND data < '2026-09-01'").fetchone()[0]
        storni = c.execute("SELECT COUNT(*) FROM movimenti_biglietti WHERE id_movimento_master IS NOT NULL AND data >= '2026-08-01' AND data < '2026-09-01'").fetchone()[0]
    assert r.totale == pytest.approx(atteso, abs=0.01) and r.annullamenti == storni
    assert r.imponibile + r.iva == pytest.approx(r.totale, abs=0.01) and r.imponibile < r.totale
    assert sum(Decimal(str(v.totale)) for v in r.dettaglio) == pytest.approx(Decimal(str(r.totale)), abs=Decimal("0.05"))


def test_incassi_periodi_non_validi(b: Biglietteria) -> None:
    for args, msg in ((("2026-13-01", "2026-12-01"), "AAAA-MM-GG"), (("2026-12-10", "2026-12-11"), "futuro"),
                      (("2024-01-01", "2026-01-01"), "troppo lungo")):
        with pytest.raises(ErroreDominio, match=msg):
            b.incassi(*args)


def test_confronto_stesse_date_anno_precedente(b: Biglietteria) -> None:
    r = b.confronta_incassi("2026-11-26", "2026-11-26")
    assert r.confronto.dal == "2025-11-26" and r.differenza == pytest.approx(r.periodo.totale - r.confronto.totale, abs=0.01)
    assert r.variazione_percentuale == pytest.approx(r.differenza / r.confronto.totale * 100, abs=0.01)
    assert "gio" in r.nota and "mer" in r.nota


def test_connessione_in_sola_lettura(b: Biglietteria) -> None:
    with pytest.raises(sqlite3.OperationalError, match="readonly"):
        b.db.execute("UPDATE targhe SET modello = 'x'")


def test_incassi_di_una_nave_uguali_alla_voce_del_raggruppamento(b: Biglietteria) -> None:
    per_nave = {v.voce: v.totale for v in b.incassi("2026-08-01", "2026-08-31", raggruppa_per="nave").dettaglio}
    etta = b.incassi("2026-08-01", "2026-08-31", "M/N Etta")
    assert etta.nave.codice == "ETT" and etta.totale == pytest.approx(per_nave["ETT Etta"], abs=0.01) and "nave" in etta.criterio
    with pytest.raises(ErroreDominio, match="sconosciuta"):
        b.incassi("2026-08-01", "2026-08-31", "Titanic")
