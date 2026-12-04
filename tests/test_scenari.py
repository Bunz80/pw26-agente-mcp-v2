import json
import re

from pw26.config import RADICE
from pw26.harness.scenari import regex_importo, segnaposto, sostituisci


def test_regex_importo_formati_italiano_inglese_e_arrotondato() -> None:
    r = regex_importo(7839.5)
    for testo in ("7.839,50 €", "7839,50", "7839.5 euro", "circa 7.840 €"):
        assert re.search(r, testo), testo
    assert not re.search(r, "7.893,50 €")


def test_segnaposto_e_scenari_coerenti(db_biglietteria, db_erp) -> None:
    valori = segnaposto(db_biglietteria, db_erp)
    assert valori["protocollo_aa"].startswith("SN-2026-") and valori["biglietto_aa"].startswith("GL26")
    assert valori["targa_sospetta"] and valori["data_sospetta"]
    scenari = json.loads((RADICE / "scenari" / "scenari.json").read_text(encoding="utf-8"))["scenari"]
    assert len(scenari) >= 10 and len({s["id"] for s in scenari}) == len(scenari)
    testo = json.dumps(sostituisci(scenari, valori))
    assert not re.search(r"\{[a-z][a-z_0-9]*\}", testo), "segnaposto non sostituiti"
    categorie = {s["categoria"] for s in scenari}
    assert {"normale", "anomalo", "scrittura"} <= categorie
