"""Parti comuni dei server MCP: annotazioni, traduzione degli errori di dominio, guasti simulati, avvio."""

from __future__ import annotations

import argparse
import functools
import logging
import os
from collections.abc import Callable
from typing import Any, TypeVar

from mcp.server.mcpserver import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from mcp.types import ToolAnnotations

LETTURA = ToolAnnotations(read_only_hint=True, destructive_hint=False, idempotent_hint=True, open_world_hint=False)
# aggiunge un documento (un nuovo protocollo); ripeterla ne creerebbe un altro, ma il backend rifiuta i duplicati
CREAZIONE = ToolAnnotations(read_only_hint=False, destructive_hint=False, idempotent_hint=False, open_world_hint=False)
# completa un campo vuoto di un documento esistente; non sovrascrive un valore già presente
AGGIORNAMENTO = ToolAnnotations(read_only_hint=False, destructive_hint=False, idempotent_hint=True, open_world_hint=False)
F = TypeVar("F", bound=Callable[..., Any])


def guasti_da_ambiente(guasti: set[str] | None) -> set[str]:
    return guasti if guasti is not None else set(filter(None, os.environ.get("PW26_GUASTI", "").split(",")))


def messaggio_non_disponibile(sistema: str) -> str:
    return (f"Il sistema {sistema} non è al momento raggiungibile: la richiesta non è stata elaborata. Il problema non dipende "
            "dai parametri indicati; riprovare più tardi o avvisare l'ufficio informatico.")


def adattatore(errore_dominio: type[Exception], guasti: set[str], sistema: str) -> Callable[[F], F]:
    """Errori di business → ToolError con il messaggio del dominio (il modello lo legge e può correggersi). Guasti (simulati o
    reali: base dati irraggiungibile, errore imprevisto) → ToolError con un messaggio esplicito di sistema non disponibile, che
    non espone dettagli interni; il dettaglio resta nel log del server."""

    def dominio(f: F) -> F:
        @functools.wraps(f)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            try:
                if f.__name__ in guasti:
                    raise RuntimeError("sistema non raggiungibile (guasto simulato)")
                return f(*args, **kwargs)
            except errore_dominio as e:
                raise ToolError(str(e)) from e
            except Exception as e:
                logging.getLogger("pw26.mcp_server").error("tool %s: %s", f.__name__, e)
                raise ToolError(messaggio_non_disponibile(sistema)) from e

        return wrapper  # type: ignore[return-value]

    return dominio


def avvia(crea: Callable[..., MCPServer], descrizione: str, porta: int, con_scritture: bool) -> None:
    ap = argparse.ArgumentParser(description=descrizione)
    ap.add_argument("--http", action="store_true", help="usa il trasporto streamable-http invece di stdio")
    ap.add_argument("--host", default="127.0.0.1", help="0.0.0.0 per esporlo in rete (server dimostrativo)")
    ap.add_argument("--porta", type=int, default=porta)
    if con_scritture:
        ap.add_argument("--sola-lettura", action="store_true", help="espone solo i tool di lettura")
    a = ap.parse_args()
    server = crea(sola_lettura=a.sola_lettura) if con_scritture else crea()
    if a.http and a.host not in ("127.0.0.1", "localhost", "::1") and con_scritture and not a.sola_lettura:
        print("ATTENZIONE: server senza autenticazione esposto in rete con i tool di scrittura attivi. "
              "Usare solo con dati sintetici in una rete di prova (oppure --sola-lettura).")
    if a.http:
        server.run("streamable-http", host=a.host, port=a.porta)
    else:
        server.run()
