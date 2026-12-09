"""Server MCP "Biglietteria": vendite, imbarchi e incassi in sola lettura.

Avvio (stdio):   uv run python -m pw26.mcp_server.biglietteria
Avvio (HTTP):    uv run python -m pw26.mcp_server.biglietteria --http --porta 8766
Base dati:       variabile PW26_DB_BIGLIETTERIA (default data/biglietteria.db), aperta in sola lettura.

Tutti i tool sono di sola lettura (read_only_hint=True) e la connessione SQLite è aperta con mode=ro: il server non può
modificare la biglietteria nemmeno per errore.
"""

from __future__ import annotations

import os
from datetime import datetime
from pathlib import Path

from mcp.server.mcpserver import MCPServer

from pw26.biglietteria.servizi import (Biglietteria, ConfrontoIncassi, ErroreDominio, ImbarcatiCorsa, Incassi, Raggruppamento, Veicolo,
                                       ViaggiVeicolo)
from pw26.config import ADESSO, DB_BIGLIETTERIA
from pw26.mcp_server.comune import LETTURA, adattatore, avvia, guasti_da_ambiente


def crea_server(percorso_db: str | Path | None = None, guasti: set[str] | None = None, adesso: datetime | None = None) -> MCPServer:
    """guasti: nomi dei tool da far fallire (simulazione di un guasto per i test); adesso: istante di riferimento."""
    b = Biglietteria(percorso_db or os.environ.get("PW26_DB_BIGLIETTERIA", DB_BIGLIETTERIA), adesso=adesso or ADESSO)
    dominio = adattatore(ErroreDominio, guasti_da_ambiente(guasti), "biglietteria")
    mcp = MCPServer(
        name="golfo-biglietteria",
        title="Golfo Linee Marittime – Biglietteria",
        version="2.0.0",
        instructions=("Biglietteria di una compagnia di traghetti del golfo di Napoli (dati sintetici), in sola lettura: veicoli, "
                      "viaggi, imbarcati per corsa, incassi. Date nel formato AAAA-MM-GG, orari HH:MM. Le navi sono indicate con il "
                      "codice e il nome dell'anagrafica comune, gli stessi usati dall'ERP."),
    )

    @mcp.tool(annotations=LETTURA)
    @dominio
    def veicolo(targa: str) -> Veicolo:
        """Categoria, tariffa e cliente di un veicolo dall'archivio targhe, con il numero di viaggi."""
        return b.veicolo(targa)

    @mcp.tool(annotations=LETTURA)
    @dominio
    def viaggi_veicolo(targa: str, dal: str, al: str | None = None) -> ViaggiVeicolo:
        """Corse di un veicolo in un periodo (senza al: un solo giorno): data, ora, tratta, nave, numero di biglietto, imbarcato sì/no."""
        return b.viaggi_veicolo(targa, dal, al or dal)

    @mcp.tool(annotations=LETTURA)
    @dominio
    def imbarcati_corsa(data: str, ora: str, partenza: str | None = None) -> ImbarcatiCorsa:
        """Persone e veicoli per categoria imbarcati su una corsa (data e ora di partenza; porto se più corse alla stessa ora)."""
        return b.imbarcati_corsa(data, ora, partenza)

    @mcp.tool(annotations=LETTURA)
    @dominio
    def incassi(dal: str, al: str | None = None, nave: str | None = None, raggruppa_per: Raggruppamento | None = None) -> Incassi:
        """Incassi della biglietteria in un periodo (senza al: un solo giorno), IVA inclusa, al netto degli annullamenti; nave e dettaglio facoltativi."""
        return b.incassi(dal, al or dal, nave, raggruppa_per)

    @mcp.tool(annotations=LETTURA)
    @dominio
    def confronta_incassi(dal: str, al: str | None = None, anno_confronto: int | None = None) -> ConfrontoIncassi:
        """Confronta gli incassi di un periodo (senza al: un solo giorno) con le stesse date di un altro anno (default: l'anno precedente)."""
        return b.confronta_incassi(dal, al or dal, anno_confronto)

    return mcp


def main() -> None:
    avvia(crea_server, "Server MCP Biglietteria (sola lettura)", 8766, con_scritture=False)


if __name__ == "__main__":
    main()
