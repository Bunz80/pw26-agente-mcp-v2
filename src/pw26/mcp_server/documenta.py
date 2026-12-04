"""Genera docs/tool.md dagli schemi reali dei tool dei due server (nome, descrizione, I/O, effetti, esempio).

Uso:  uv run python -m pw26.mcp_server.documenta
"""

from __future__ import annotations

import asyncio
import json
from datetime import datetime

from mcp import Client

from pw26.config import ADESSO, DB_BIGLIETTERIA, DB_ERP, RADICE
from pw26.mcp_server import biglietteria, erp

ESEMPI = {
    "veicolo": {"targa": "BB333FF"},
    "viaggi_veicolo": {"targa": "AA123BB", "dal": "2026-08-01", "al": "2026-08-31"},
    "imbarcati_corsa": {"data": "2026-08-15", "ora": "08:10"},
    "incassi": {"dal": "2026-11-26", "al": "2026-11-26", "raggruppa_per": "modalita"},
    "confronta_incassi": {"dal": "2026-11-26", "al": "2026-11-26"},
    "cerca_sinistri": {"dal": "2026-08-15", "al": "2026-08-15"},
    "equipaggio": {"nave": "Etta", "data": "2026-08-15"},
    "costo_personale": {"dal": "2026-08-01", "al": "2026-08-31", "unita": "Etta", "raggruppa_per": "mansione"},
    "acquisti": {"dal": "2026-01-01", "al": "2026-11-27", "nave": "Michela", "raggruppa_per": "categoria"},
    "registra_sinistro": {"data_evento": "2026-11-20", "nave": "Luisa", "tipo": "Infortunio", "evento": "Caduta sulla scala passeggeri",
                          "utente": "Anna Bianchi", "luogo": "scala passeggeri"},
    "collega_biglietto_sinistro": {"protocollo": "SN-2026-028", "biglietto": "GL26020016646"},
}
EFFETTI = {
    "registra_sinistro": ("Inserisce un protocollo nella sezione Sinistri. Il numero (`SN-{anno}-{progressivo}`) è assegnato dal sistema "
                          "incrementando `sequential_numbers` nella stessa transazione (`BEGIN IMMEDIATE`), quindi due registrazioni "
                          "concorrenti non ricevono lo stesso numero. Stato iniziale `aperto`, `created_by` = `assistente`. Rifiutata se "
                          "esiste già un sinistro per la stessa targa e data dell'evento, se la nave non è nell'anagrafica comune o se la "
                          "data è futura."),
    "collega_biglietto_sinistro": ("Valorizza il campo `biglietto` del sinistro (in `custom_fields`). Non sovrascrive: se il sinistro ha già "
                                   "un biglietto diverso la richiesta è rifiutata, se ha già lo stesso biglietto non cambia nulla. "
                                   "Il numero deve avere il formato dei biglietti (`GL` + 11 cifre)."),
}


def _accorcia(testo: str, righe: int = 40) -> str:
    r = testo.splitlines()
    return "\n".join(r[:righe] + (["…"] if len(r) > righe else []))


async def genera() -> str:
    out = ["# Documentazione dei tool MCP", "", "Generata da `pw26.mcp_server.documenta` sugli schemi effettivi dei due server, "
           f"con data di riferimento {ADESSO:%Y-%m-%d %H:%M}.", ""]
    server = {"golfo-biglietteria": biglietteria.crea_server(DB_BIGLIETTERIA, adesso=ADESSO),
              "golfo-erp": erp.crea_server(DB_ERP, sola_lettura=False, adesso=ADESSO)}
    elenco = []
    async with Client(server["golfo-biglietteria"]) as b, Client(server["golfo-erp"]) as e:
        for nome, c in (("golfo-biglietteria", b), ("golfo-erp", e)):
            elenco += [(nome, c, t) for t in (await c.list_tools()).tools]
        out += ["| Tool | Server | Tipo | Descrizione |", "|---|---|---|---|"]
        for nome, _, t in elenco:
            tipo = "lettura" if t.annotations and t.annotations.read_only_hint else "scrittura"
            out.append(f"| `{t.name}` | {nome} | {tipo} | {t.description.splitlines()[0]} |")
        for nome, c, t in elenco:
            scrive = not (t.annotations and t.annotations.read_only_hint)
            out += ["", f"## `{t.name}` ({nome})", "", t.description, "",
                    f"**Effetti sui dati:** {EFFETTI.get(t.name, 'Nessuno (sola lettura).')}", "",
                    "**Schema di ingresso**", "", "```json", json.dumps(t.input_schema, indent=2, ensure_ascii=False), "```", "",
                    "**Schema di uscita**", "", "```json", _accorcia(json.dumps(t.output_schema, indent=2, ensure_ascii=False)), "```", "",
                    "**Esempio di invocazione**", "", "```json", json.dumps(ESEMPI[t.name], ensure_ascii=False), "```"]
            if not scrive:
                r = await c.call_tool(t.name, ESEMPI[t.name])
                esito = r.structured_content if not r.is_error else {"errore": r.content[0].text}
                out += ["", "**Risposta (estratto)**", "", "```json", _accorcia(json.dumps(esito, indent=2, ensure_ascii=False), 25), "```"]
            else:
                out += ["", "_Tool di scrittura: nell'harness viene eseguito solo dopo conferma esplicita dell'operatore (human-in-the-loop)._"]
    return "\n".join(out) + "\n"


def main() -> None:
    dest = RADICE / "docs" / "tool.md"
    dest.parent.mkdir(exist_ok=True)
    dest.write_text(asyncio.run(genera()), encoding="utf-8")
    print(f"scritto {dest}")


if __name__ == "__main__":
    main()
