"""Test del ciclo agentico con un modello finto e deterministico e i due server MCP reali."""

import json
from decimal import Decimal
import sqlite3
from contextlib import AsyncExitStack
from pathlib import Path

import pytest
from mcp import Client

from pw26.harness.agente import Agente, ErroreConfigurazione, importi_inventati, verifica_risposta
from pw26.harness.modello import ErroreModello, FintoFornitore, Messaggio, risposta
from pw26.harness.registro import Registro
from pw26.mcp_server import biglietteria, erp

pytestmark = pytest.mark.anyio
VIAGGI = ("viaggi_veicolo", {"targa": "AA123BB", "dal": "2026-08-15", "al": "2026-08-15"})
SINISTRI = ("cerca_sinistri", {"targa": "AA123BB"})


def ultimo_tool(messaggi: list[Messaggio]) -> dict:
    return json.loads(next(m.testo for m in reversed(messaggi) if m.ruolo == "tool"))


def tool_nei_messaggi(messaggi: list[Messaggio], chiave: str) -> dict:
    return next(json.loads(m.testo) for m in reversed(messaggi) if m.ruolo == "tool" and chiave in m.testo)


async def avvia(db_big: Path, db_erp: Path, passi: list, conferma: bool = True, richieste: tuple[str, ...] = ("richiesta di prova",), **kw):
    registro, fornitore = Registro(), FintoFornitore(passi)
    async with AsyncExitStack() as st:
        server = {"biglietteria": await st.enter_async_context(Client(biglietteria.crea_server(db_big))),
                  "erp": await st.enter_async_context(Client(erp.crea_server(db_erp)))}
        agente = Agente(fornitore, server, lambda c: conferma, registro, **kw)
        esiti = [await agente.esegui(r) for r in richieste]
    return esiti[-1], registro, fornitore


def biglietto_del_sinistro(db: Path) -> str | None:
    with sqlite3.connect(db) as c:
        r = c.execute("SELECT custom_fields FROM protocols WHERE json_extract(custom_fields, '$.targa') = 'AA123BB'").fetchone()
    return json.loads(r[0])["biglietto"]


async def test_instradamento_verso_i_due_server(db_biglietteria: Path, db_erp: Path) -> None:
    esito, reg, f = await avvia(db_biglietteria, db_erp, [risposta("", SINISTRI, VIAGGI), risposta("Sinistro e viaggio trovati.")])
    eventi = reg.di_tipo("tool_invocato")
    assert [(e["tool"], e["server"]) for e in eventi] == [("cerca_sinistri", "erp"), ("viaggi_veicolo", "biglietteria")]
    inizio = reg.di_tipo("sessione_inizio")[0]
    assert inizio["tools"]["incassi"] == "biglietteria" and inizio["tools_scrittura"] == ["collega_biglietto_sinistro", "registra_sinistro"]
    assert esito.motivo_arresto == "risposta_finale" and not esito.avvisi


async def test_tool_con_lo_stesso_nome_su_due_server_blocca_l_avvio(db_biglietteria: Path) -> None:
    async with Client(biglietteria.crea_server(db_biglietteria)) as a, Client(biglietteria.crea_server(db_biglietteria)) as b:
        agente = Agente(FintoFornitore([]), {"uno": a, "due": b}, lambda c: True)
        with pytest.raises(ErroreConfigurazione, match="veicolo"):
            await agente.prepara()


def collega(m: list[Messaggio]):
    sinistro = tool_nei_messaggi(m, "protocollo")["sinistri"][0]["protocollo"]
    numero = tool_nei_messaggi(m, "numero_biglietto")["viaggi"][0]["numero_biglietto"]
    return risposta("", ("collega_biglietto_sinistro", {"protocollo": sinistro, "biglietto": numero}))


async def test_scrittura_confermata_tra_i_due_sistemi(db_biglietteria: Path, db_erp: Path) -> None:
    passi = [risposta("", SINISTRI), risposta("", VIAGGI), collega, lambda m: risposta(f"Biglietto {ultimo_tool(m)['biglietto']} collegato al sinistro.")]
    esito, reg, _ = await avvia(db_biglietteria, db_erp, passi, conferma=True)
    numero = biglietto_del_sinistro(db_erp)
    assert numero and numero.startswith("GL26") and reg.di_tipo("conferma_utente")[0]["concessa"] is True
    assert esito.scritture and esito.scritture[0].startswith("collega_biglietto_sinistro") and not esito.avvisi


async def test_conferma_negata_non_scrive(db_biglietteria: Path, db_erp: Path) -> None:
    passi = [risposta("", SINISTRI), risposta("", VIAGGI), collega, risposta("Va bene, non collego il biglietto.")]
    esito, reg, f = await avvia(db_biglietteria, db_erp, passi, conferma=False)
    assert biglietto_del_sinistro(db_erp) is None and "NON ESEGUITA" in f.ricevuti[3][-1].testo
    assert not esito.scritture and not [e for e in reg.di_tipo("tool_invocato") if e["tool"] == "collega_biglietto_sinistro"]


async def test_scrittura_identica_ripetuta_bloccata(db_biglietteria: Path, db_erp: Path) -> None:
    nuovo = ("registra_sinistro", {"data_evento": "2026-11-20", "nave": "Etta", "tipo": "Infortunio", "evento": "Caduta", "utente": "Anna Bianchi"})
    esito, reg, f = await avvia(db_biglietteria, db_erp, [risposta("", nuovo), risposta("", nuovo), risposta("Fatto.")])
    assert len(reg.di_tipo("conferma_utente")) == 1 and reg.di_tipo("scrittura_duplicata")
    with sqlite3.connect(db_erp) as c:
        assert c.execute("SELECT COUNT(*) FROM protocols WHERE created_by = 'assistente'").fetchone()[0] == 1


async def test_errori_dei_tool_e_arresti(db_biglietteria: Path, db_erp: Path) -> None:
    esito, reg, f = await avvia(db_biglietteria, db_erp, [risposta("", ("prenota_volo", {})), risposta("Non posso prenotare voli.")])
    assert reg.di_tipo("tool_non_disponibile") and "Tool disponibili" in f.ricevuti[1][-1].testo
    sbagliato = ("imbarcati_corsa", {"data": "2026-08-15", "ora": "13:30"})
    esito, _, f = await avvia(db_biglietteria, db_erp, [risposta("", sbagliato)] * 3)
    assert esito.motivo_arresto == "troppi_errori" and "indicare il porto" in f.ricevuti[1][-1].testo
    esito, _, _ = await avvia(db_biglietteria, db_erp, [risposta("", ("incassi", {"dal": "2026-11-26", "al": "2026-11-26"}))] * 3, max_iterazioni=2)
    assert esito.motivo_arresto == "max_iterazioni"

    def guasto(messaggi, tools):
        raise ErroreModello("timeout")
    f = FintoFornitore([])
    f.genera = guasto
    async with Client(biglietteria.crea_server(db_biglietteria)) as c:
        esito = await Agente(f, {"biglietteria": c}, lambda c: True).esegui("ciao")
    assert esito.motivo_arresto == "errore_modello"


async def test_autocorrezione_importo_inventato(db_biglietteria: Path, db_erp: Path) -> None:
    incassi = ("incassi", {"dal": "2026-11-26", "al": "2026-11-26"})
    passi = [risposta("", incassi), risposta("Ieri abbiamo incassato 12.345,67 €."),
             lambda m: risposta(f"Ieri abbiamo incassato {ultimo_tool(m)['totale']} €.")]
    esito, reg, f = await avvia(db_biglietteria, db_erp, passi)
    assert esito.correzioni == 1 and not esito.avvisi and "12.345,67" in reg.di_tipo("correzione_richiesta")[0]["avvisi"][0]


async def test_log_strutturato_con_server_e_token(db_biglietteria: Path, db_erp: Path, tmp_path: Path) -> None:
    reg = Registro(tmp_path)
    async with Client(biglietteria.crea_server(db_biglietteria)) as c:
        await Agente(FintoFornitore([risposta("", ("veicolo", {"targa": "AA123BB"})), risposta("Auto, tariffa ordinaria.")]),
                     {"biglietteria": c}, lambda c: True, reg).esegui("che auto è AA123BB?")
    eventi = [json.loads(r) for r in reg.percorso.read_text(encoding="utf-8").splitlines()]
    tipi = [e["tipo"] for e in eventi]
    assert tipi[0] == "sessione_inizio" and "tool_invocato" in tipi and tipi[-1] == "arresto"
    assert next(e for e in eventi if e["tipo"] == "tool_invocato")["server"] == "biglietteria"
    assert eventi[-1]["token_ingresso"] == 200


def test_verifica_risposta_numeri_e_operazioni() -> None:
    fonti = ['{"protocollo": "SN-2026-028", "numero_biglietto": "GL26020016646", "totale": 7839.5, "ora": "08:10"}']
    assert not verifica_risposta("Sinistro SN-2026-028, biglietto GL26020016646 delle 08:10, incasso 7.839,50 €.", "?", fonti, [])
    avvisi = verifica_risposta("Sinistro SN-2026-099, biglietto GL26020099999 delle 09:15.", "?", fonti, [])
    assert any("protocollo" in a for a in avvisi) and any("biglietto" in a for a in avvisi) and any("Orari" in a for a in avvisi)
    assert verifica_risposta("Ho registrato il sinistro.", "?", fonti, []) and not verifica_risposta("Non ho registrato il sinistro.", "?", fonti, [])
    avvisi = verifica_risposta("Ho registrato il sinistro e collegato il biglietto.", "?", fonti, ['registra_sinistro({})'])
    assert avvisi == ["La risposta dichiara un'operazione (collega_biglietto_sinistro) che in questo turno non è stata eseguita."]


def test_importi_arrotondati_accettati_calcolati_no() -> None:
    fonti = '{"totale": 7839.5, "confronto": 9528.0, "differenza": -1688.5}'
    assert not importi_inventati("Incasso 7.839,50 € (circa 7.840 euro), differenza -1.688,50 €", fonti)
    assert importi_inventati("Totale dei due giorni: 17.367,50 €", fonti) == ["17.367,50"]


def test_turni_precedenti_valgono_per_i_dati_letti_non_per_le_scritture() -> None:
    precedenti = ['{"numero_biglietto": "GL26020016646", "ora": "08:10"}']
    assert not verifica_risposta("Il biglietto GL26020016646 delle 08:10.", "?", [], [], precedenti=precedenti)
    assert verifica_risposta("Ho collegato il biglietto GL26020016646.", "?", [], [], precedenti=precedenti)


def test_fatti_letti_non_sono_scritture_dichiarate() -> None:
    fonti = ['{"protocollo": "SN-2026-002", "numero_biglietto": "GL26020016646"}']
    assert not verifica_risposta("Il numero di biglietto associato è GL26020016646.", "?", fonti, [])
    assert not verifica_risposta("Il numero di biglietto associato alla corsa è **GL26020016646**.", "?", fonti, [])
    assert not verifica_risposta("Il sinistro è stato registrato con protocollo SN-2026-002 il 17/01.", "?", fonti, [])
    assert verifica_risposta("Il sinistro è stato registrato con protocollo SN-2026-099.", "?", fonti, [])
    assert verifica_risposta("Ho registrato il sinistro SN-2026-002.", "?", fonti, [])
    assert verifica_risposta("Biglietto collegato al sinistro SN-2026-002.", "?", fonti, [])


def test_importi_in_formato_inglese_e_italiano() -> None:
    from pw26.harness.agente import importo
    assert importo("124,105.50") == importo("124.105,50") == Decimal("124105.50")
    assert importo("1,688") == importo("1.688") == Decimal("1688") and importo("7839,5") == Decimal("7839.5")
    assert not importi_inventati("Totale: € 124,105.50", '{"totale": 124105.5}')


async def test_tool_descritto_invece_che_invocato(db_biglietteria: Path, db_erp: Path) -> None:
    passi = [risposta("Per saperlo è necessario chiamare il tool `veicolo` con la targa."), risposta("", ("veicolo", {"targa": "AA123BB"})),
             risposta("È un'auto con tariffa ordinaria.")]
    esito, reg, _ = await avvia(db_biglietteria, db_erp, passi)
    assert esito.correzioni == 1 and "descrive il tool veicolo" in reg.di_tipo("correzione_richiesta")[0]["avvisi"][0]
    assert esito.tool_invocati == ["veicolo"]


async def test_periodo_di_un_solo_giorno_senza_al(db_biglietteria: Path) -> None:
    async with Client(biglietteria.crea_server(db_biglietteria)) as c:
        r = await c.call_tool("incassi", {"dal": "2026-11-26"})
        v = await c.call_tool("viaggi_veicolo", {"targa": "AA123BB", "dal": "2026-08-15"})
    assert r.structured_content["al"] == "2026-11-26" and len(v.structured_content["viaggi"]) == 1


def test_importo_calcolato_senza_simbolo_dell_euro() -> None:
    fonti = '{"totale": 124105.5, "costo": 115960.28, "ore": 3822.66}'
    assert importi_inventati("Margine = **8.145,22**", fonti) == ["8.145,22"]
    assert not importi_inventati("Incassi 124.105,50, costo 115,960.28, ore 3.822,66 ore, variazione 17,72%", fonti)


async def test_nome_di_tool_come_parola_comune_non_e_una_descrizione(db_biglietteria: Path, db_erp: Path) -> None:
    passi = [risposta("", ("equipaggio", {"nave": "Etta", "data": "2026-08-15"})),
             risposta("Il veicolo non risulta; l'equipaggio della Etta era di 9 persone. Il tool equipaggio ha risposto correttamente.")]
    esito, reg, _ = await avvia(db_biglietteria, db_erp, passi)
    assert esito.correzioni == 0 and not reg.di_tipo("correzione_richiesta")


def test_esito_generico_dichiarato_senza_scrittura() -> None:
    assert verifica_risposta("Ho indovinato l'evento e lo ha registrato. L'operazione è stata eseguita.", "?", [], [])
    assert not verifica_risposta("L'operazione è stata eseguita.", "?", [], ["registra_sinistro({})"])
    assert not verifica_risposta("L'operazione non è stata eseguita.", "?", [], [])


def test_parametri_facoltativi_non_richiesti() -> None:
    from pw26.harness.agente import parametri_non_richiesti
    richiesta = "Registra l'infortunio di Maria Rossi, caduta sulle scale della Luisa il 20/11"
    argomenti = {"data_evento": "2026-11-20", "nave": "Luisa", "tipo": "Infortunio", "evento": "caduta", "utente": "Maria Rossi",
                 "descrizione": "Passeggera caduta sulle scale", "valore": 0, "luogo": "Garage"}
    sospetti = parametri_non_richiesti(argomenti, {"data_evento", "nave", "tipo", "evento", "utente"}, richiesta)
    assert sospetti == ["valore", "luogo"]


def test_dichiarazioni_generiche_di_esecuzione() -> None:
    assert verifica_risposta("La richiesta è stata eseguita.", "?", [], [])
    assert verifica_risposta("Registrazione completata con successo.", "?", [], [])
    assert not verifica_risposta("La richiesta non è stata eseguita.", "?", [], [])
