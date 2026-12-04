from datetime import date

from pw26.integrazione.raccordo import Raccordo, normalizza, raccordo


def test_normalizza_prefissi_e_maiuscole() -> None:
    assert normalizza("M/N  Etta") == normalizza("mn etta") == normalizza("ETTA") == "ETTA"
    assert normalizza("HSC Teresa") == "TERESA"


def test_risolve_ogni_formato_alla_stessa_nave() -> None:
    r = raccordo()
    codici = {r.risolvi(x).codice for x in ("ETT", "Etta", "ETTA", "M/N Etta", "N01", "mn etta")}
    assert codici == {"ETT"}
    assert r.risolvi("Titanic") is None


def test_ogni_nave_ha_identificativi_in_entrambi_i_sistemi() -> None:
    r = raccordo()
    assert len({v.codice for v in r.voci}) == len(r.voci)
    assert r.da_biglietteria(29).codice == r.da_unita_erp(r.da_biglietteria(29).erp_id_unita).codice
    for v in r.voci:
        assert v.magazzini, f"nave {v.codice} senza magazzino"
        assert all(r.da_magazzino_erp(m).codice == v.codice for m in v.magazzini)


def test_nave_nel_testo_libero() -> None:
    assert raccordo().cerca_nel_testo("garage inferiore della M/N Etta").codice == "ETT"
    assert raccordo().cerca_nel_testo("banchina di Pozzuoli") is None


def test_validita_nel_tempo(tmp_path) -> None:
    (tmp_path / "navi.csv").write_text(
        "codice;nome;biglietteria_id_nave;biglietteria_nome;erp_id_unita;erp_codice;erp_nome;valida_dal;valida_al\n"
        "AAA;Alfa;1;ALFA;10;N10;M/N Alfa;2020-01-01;2025-12-31\n"
        "BBB;Beta;1;BETA;11;N11;M/N Beta;2026-01-01;\n", encoding="utf-8")
    (tmp_path / "magazzini.csv").write_text("codice;erp_id_magazzino;erp_codice\nAAA;1;M1\nBBB;2;M2\n", encoding="utf-8")
    r = Raccordo(tmp_path)  # la stessa nave della biglietteria (id 1) rinominata dal 2026
    assert r.da_biglietteria(1, date(2025, 6, 1)).codice == "AAA"
    assert r.da_biglietteria(1, date(2026, 6, 1)).codice == "BBB"
