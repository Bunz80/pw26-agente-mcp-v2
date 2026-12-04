import json

from pw26.harness.cli import anteprima
from pw26.harness.modello import ChiamataTool

LETTI = [json.dumps({"sinistri": [{"protocollo": "SN-2026-028", "data_protocollo": "2026-08-17", "data_evento": "2026-08-15", "tipo": "Autovettura",
                                   "targa": "AA123BB", "nave": {"codice": "ETT", "nome": "Etta"}}]}),
         json.dumps({"viaggi": [{"numero_biglietto": "GL26020016646", "imbarcato": True, "corsa": {"data": "2026-08-15", "ora": "08:10",
                                 "partenza": "Ischia", "arrivo": "Pozzuoli", "nave": {"codice": "ETT", "nome": "Etta"}}}]})]


def test_anteprima_del_collegamento_dai_dati_letti() -> None:
    righe = anteprima(ChiamataTool("c", "collega_biglietto_sinistro", {"protocollo": "SN-2026-028", "biglietto": "GL26020016646"}), LETTI)
    assert "SN-2026-028" in righe[0] and "AA123BB" in righe[0]
    assert "08:10, Ischia → Pozzuoli, Etta (ETT) · imbarcato" in righe[1]


def test_anteprima_segnala_dati_non_letti() -> None:
    righe = anteprima(ChiamataTool("c", "collega_biglietto_sinistro", {"protocollo": "SN-2026-999", "biglietto": "GL26029999999"}), LETTI)
    assert all("NON presente" in r for r in righe)


def test_anteprima_registrazione() -> None:
    righe = anteprima(ChiamataTool("c", "registra_sinistro", {"data_evento": "2026-11-20", "nave": "Etta", "tipo": "Infortunio", "utente": "Anna Bianchi"}))
    assert righe == ["nuovo sinistro: evento del 2026-11-20 · Infortunio  · nave Etta · segnalato da Anna Bianchi"]
