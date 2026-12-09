from pathlib import Path

import pytest
from mcp import Client

from pw26.mcp_server import biglietteria, erp

pytestmark = pytest.mark.anyio


async def test_tool_della_biglietteria_tutti_in_lettura(db_biglietteria: Path) -> None:
    async with Client(biglietteria.crea_server(db_biglietteria)) as c:
        tools = {t.name: t for t in (await c.list_tools()).tools}
    assert set(tools) == {"veicolo", "viaggi_veicolo", "imbarcati_corsa", "incassi", "confronta_incassi"}
    assert all(t.annotations.read_only_hint for t in tools.values())
    for t in tools.values():
        assert t.description and t.input_schema["type"] == "object" and t.output_schema


async def test_tool_dell_erp_e_annotazioni(db_erp: Path) -> None:
    async with Client(erp.crea_server(db_erp)) as c:
        tools = {t.name: t for t in (await c.list_tools()).tools}
    assert set(tools) == {"cerca_sinistri", "equipaggio", "costo_personale", "acquisti", "registra_sinistro", "collega_biglietto_sinistro"}
    scrittura = {n for n, t in tools.items() if not t.annotations.read_only_hint}
    assert scrittura == {"registra_sinistro", "collega_biglietto_sinistro"}
    assert not any(t.annotations.destructive_hint for t in tools.values())  # nessun tool cancella o sovrascrive


async def test_nessun_nome_di_tool_in_comune(db_biglietteria: Path, db_erp: Path) -> None:
    async with Client(biglietteria.crea_server(db_biglietteria)) as b, Client(erp.crea_server(db_erp)) as e:
        nb = {t.name for t in (await b.list_tools()).tools}
        ne = {t.name for t in (await e.list_tools()).tools}
    assert not nb & ne


async def test_dati_strutturati_ed_errori_di_dominio(db_biglietteria: Path) -> None:
    async with Client(biglietteria.crea_server(db_biglietteria)) as c:
        ok = await c.call_tool("veicolo", {"targa": "AA123BB"})
        ko = await c.call_tool("imbarcati_corsa", {"data": "2026-08-15", "ora": "13:30"})
        non_valido = await c.call_tool("incassi", {"dal": "2026-11-01", "al": "2026-11-02", "raggruppa_per": "colore"})
    assert not ok.is_error and ok.structured_content["categoria"] == "auto"
    assert ko.is_error and "indicare il porto" in ko.content[0].text
    assert non_valido.is_error


async def test_guasto_simulato(db_erp: Path) -> None:
    async with Client(erp.crea_server(db_erp, guasti={"equipaggio"})) as c:
        r = await c.call_tool("equipaggio", {"nave": "Etta", "data": "2026-08-15"})
        ok = await c.call_tool("cerca_sinistri", {"targa": "AA123BB"})
    assert r.is_error and "guasto simulato" not in r.content[0].text and not ok.is_error  # dettaglio interno non esposto
    assert "non è al momento raggiungibile" in r.content[0].text and "non dipende dai parametri" in r.content[0].text


async def test_erp_in_sola_lettura_non_espone_le_scritture(db_erp: Path) -> None:
    async with Client(erp.crea_server(db_erp, sola_lettura=True)) as c:
        nomi = {t.name for t in (await c.list_tools()).tools}
        r = await c.call_tool("registra_sinistro", {"data_evento": "2026-11-20", "nave": "Etta", "tipo": "Infortunio", "evento": "x", "utente": "y"})
    assert "registra_sinistro" not in nomi and "collega_biglietto_sinistro" not in nomi and r.is_error
