"""Interfaccia a riga di comando dell'assistente di back-office.

Uso:
  uv run python -m pw26.harness.cli                                   # server MCP in-process, modello da PW26_MODELLO
  uv run python -m pw26.harness.cli --modello ollama:qwen3:4b-instruct
  uv run python -m pw26.harness.cli --biglietteria http://<host>:8766/mcp --erp http://<host>:8767/mcp   # server in rete
  uv run python -m pw26.harness.cli --richiesta "quanto abbiamo incassato ieri?"                         # singola richiesta
"""

from __future__ import annotations

import argparse
import json
import logging
from collections.abc import Callable
from contextlib import AsyncExitStack
from datetime import date, datetime, time
from typing import Any

import anyio
from mcp import Client

from pw26.config import RADICE
from pw26.harness.agente import Agente
from pw26.harness.modello import ChiamataTool, crea_fornitore
from pw26.harness.registro import Registro
from pw26.mcp_server import biglietteria, erp


def trova(letti: list[str] | None, condizione: Callable[[dict[str, Any]], bool]) -> dict[str, Any] | None:
    """L'oggetto più recente, tra i risultati dei tool letti nella sessione, che soddisfa la condizione."""
    for testo in reversed(letti or []):
        try:
            pila = [json.loads(testo)]
        except ValueError:
            continue
        while pila:
            x = pila.pop()
            if isinstance(x, dict):
                if condizione(x):
                    return x
                pila.extend(x.values())
            elif isinstance(x, list):
                pila.extend(x)
    return None


def anteprima(c: ChiamataTool, letti: list[str] | None = None) -> list[str]:
    """Riscontro leggibile dell'operazione da confermare, preso dai risultati dei tool di lettura (mai dal testo del modello).
    Un numero di biglietto o un protocollo che nessun tool ha restituito viene segnalato: va verificato prima di confermare."""
    a = c.argomenti
    righe: list[str] = []
    biglietto = a.get("biglietto")
    if biglietto:
        v = trova(letti, lambda x: x.get("numero_biglietto") == str(biglietto).upper())
        if v:
            co = v["corsa"]
            nave = f"{co['nave']['nome']} ({co['nave']['codice']})" if co.get("nave") else "nave non indicata"
            righe.append(f"biglietto: {biglietto} · {co['data']} ore {co['ora']}, {co['partenza']} → {co['arrivo']}, {nave} · "
                         f"{'imbarcato' if v['imbarcato'] else 'NON imbarcato'}")
        else:
            righe.append(f"biglietto: {biglietto} NON presente nei viaggi letti in questa sessione: verificare")
    if c.nome == "collega_biglietto_sinistro":
        s = trova(letti, lambda x: x.get("protocollo") == str(a.get("protocollo", "")).upper())
        righe.insert(0, f"sinistro: {s['protocollo']} del {s['data_protocollo']} · evento {s['data_evento']} · {s.get('tipo')} "
                        f"{s.get('targa') or ''} · {s['nave']['nome'] if s.get('nave') else s.get('luogo')}" if s
                     else f"sinistro: {a.get('protocollo')} NON presente nelle ricerche di questa sessione: verificare")
    if c.nome == "registra_sinistro":
        righe.insert(0, f"nuovo sinistro: evento del {a.get('data_evento')} · {a.get('tipo')} {a.get('targa') or ''} · nave {a.get('nave')} · "
                        f"segnalato da {a.get('utente')}")
    return righe


def conferma_da_terminale(letti: Callable[[], list[str]]):
    def conferma(c: ChiamataTool) -> bool:
        print("\n⚠  L'assistente vuole eseguire un'operazione di SCRITTURA:")
        print(f"   {c.nome}({json.dumps(c.argomenti, ensure_ascii=False)})")
        for riga in anteprima(c, letti()):
            print(f"   {riga}")
        if c.non_richiesti:
            valori = ", ".join(f"{n}={json.dumps(c.argomenti[n], ensure_ascii=False)}" for n in c.non_richiesti)
            print(f"   ⚠ aggiunti dall'assistente, non presenti nella richiesta: {valori}")
        return input("   Confermi? [s/N] ").strip().lower() in ("s", "si", "sì", "y")
    return conferma


async def sessione(args: argparse.Namespace) -> None:
    oggi = date.fromisoformat(args.oggi)
    adesso = datetime.combine(oggi, time(12, 0))
    sorgenti = {"biglietteria": args.biglietteria or biglietteria.crea_server(adesso=adesso),
                "erp": args.erp or erp.crea_server(adesso=adesso)}
    registro = Registro(RADICE / "logs")
    async with AsyncExitStack() as pila:
        client = {nome: await pila.enter_async_context(Client(s)) for nome, s in sorgenti.items()}
        agente = Agente(crea_fornitore(args.modello), client, conferma_da_terminale(lambda: agente.dati_letti()), registro,
                        max_iterazioni=args.max_iterazioni, oggi=oggi)
        await agente.prepara()
        print(f"Golfo Linee Marittime – assistente di back-office ({agente.fornitore.nome}). Log: {registro.percorso.relative_to(RADICE)}")
        richieste = [args.richiesta] if args.richiesta else None
        while True:
            testo = richieste.pop(0) if richieste else (None if args.richiesta else input("\n> ").strip())
            if not testo or testo.lower() in ("esci", "exit", "quit"):
                break
            esito = await agente.esegui(testo)
            print(f"\n{esito.risposta}")
            for a in esito.avvisi:
                print(f"\n⚠  VERIFICA: {a}")
            print("\nOperazioni sui dati eseguite: " + ("; ".join(esito.scritture) if esito.scritture else "nessuna"))
            print(f"[{esito.motivo_arresto} · {esito.iterazioni} passi · token {esito.token_ingresso}+{esito.token_uscita} · tool: {', '.join(esito.tool_invocati) or '-'}]")


def main() -> None:
    logging.getLogger("httpx").setLevel(logging.WARNING)
    ap = argparse.ArgumentParser(description="Assistente di back-office Golfo Linee Marittime")
    ap.add_argument("--modello", help="es. ollama:qwen3:4b-instruct oppure openai:<modello> (default: PW26_MODELLO)")
    ap.add_argument("--biglietteria", help="URL del server MCP della biglietteria (default: in-process)")
    ap.add_argument("--erp", help="URL del server MCP dell'ERP (default: in-process)")
    ap.add_argument("--richiesta", help="esegue una sola richiesta ed esce")
    ap.add_argument("--max-iterazioni", type=int, default=12)
    ap.add_argument("--oggi", default="2026-11-27", help="data di riferimento di agente e backend locali, ore 12:00")
    anyio.run(sessione, ap.parse_args())


if __name__ == "__main__":
    main()
