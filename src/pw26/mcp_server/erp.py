"""Server MCP "ERP": protocollo dei sinistri, equipaggi e costo del personale, acquisti.

Avvio (stdio):   uv run python -m pw26.mcp_server.erp
Avvio (HTTP):    uv run python -m pw26.mcp_server.erp --http --porta 8767
Base dati:       variabile PW26_DB_ERP (default data/erp.db)

Due tool scrivono (read_only_hint=False) e nell'harness richiedono la conferma dell'operatore: registra_sinistro aggiunge un
protocollo, collega_biglietto_sinistro completa il numero di biglietto di un sinistro che non lo ha. Nessun tool cancella o
sovrascrive dati. Con --sola-lettura i tool di scrittura non vengono registrati e la base dati è aperta con mode=ro.

Sicurezza: il server non ha autenticazione e la conferma umana è nell'harness. In HTTP ascolta di default su 127.0.0.1.
"""

from __future__ import annotations

import os
from datetime import datetime
from pathlib import Path

from mcp.server.mcpserver import MCPServer

from pw26.config import ADESSO, DB_ERP
from pw26.erp.servizi import Acquisti, CostoPersonale, ElencoSinistri, Equipaggio, Erp, ErroreDominio, RaggruppaAcquisti, RaggruppaCosti, Sinistro
from pw26.mcp_server.comune import AGGIORNAMENTO, CREAZIONE, LETTURA, adattatore, avvia, guasti_da_ambiente


def crea_server(percorso_db: str | Path | None = None, guasti: set[str] | None = None, sola_lettura: bool = False,
                adesso: datetime | None = None) -> MCPServer:
    e = Erp(percorso_db or os.environ.get("PW26_DB_ERP", DB_ERP), adesso=adesso or ADESSO, sola_lettura=sola_lettura)
    dominio = adattatore(ErroreDominio, guasti_da_ambiente(guasti), "ERP")
    mcp = MCPServer(
        name="golfo-erp",
        title="Golfo Linee Marittime – ERP",
        version="2.0.0",
        instructions=("ERP di una compagnia di traghetti (dati sintetici): protocollo dei sinistri, turni ed equipaggi, costo del "
                      "personale, acquisti per nave. Date nel formato AAAA-MM-GG. Le navi si indicano con il codice o il nome "
                      "dell'anagrafica comune, gli stessi della biglietteria. Il numero di protocollo lo assegna il sistema."),
    )

    @mcp.tool(annotations=LETTURA)
    @dominio
    def cerca_sinistri(dal: str | None = None, al: str | None = None, targa: str | None = None, nave: str | None = None,
                       stato: str | None = None) -> ElencoSinistri:
        """Sinistri protocollati o avvenuti in un periodo, oppure per targa, nave o stato."""
        return e.cerca_sinistri(dal, al, targa, nave, stato)

    @mcp.tool(annotations=LETTURA)
    @dominio
    def equipaggio(nave: str, data: str) -> Equipaggio:
        """Equipaggio di turno su una nave in una data: mansione, dipendente, orario; assenti a parte."""
        return e.equipaggio(nave, data)

    @mcp.tool(annotations=LETTURA)
    @dominio
    def costo_personale(dal: str, al: str, unita: str | None = None, raggruppa_per: RaggruppaCosti = "unita") -> CostoPersonale:
        """Costo del personale dai turni e dai contratti (ore ordinarie, straordinarie, notturne, buoni pasto) per nave o ufficio."""
        return e.costo_personale(dal, al, unita, raggruppa_per)

    @mcp.tool(annotations=LETTURA)
    @dominio
    def acquisti(dal: str, al: str, nave: str | None = None, raggruppa_per: RaggruppaAcquisti = "fornitore") -> Acquisti:
        """Ordini di acquisto in un periodo, per nave facoltativa, con totali per fornitore, categoria, nave o mese."""
        return e.acquisti(dal, al, nave, raggruppa_per)

    if sola_lettura:
        return mcp

    @mcp.tool(annotations=CREAZIONE)
    @dominio
    def registra_sinistro(data_evento: str, nave: str, tipo: str, evento: str, utente: str, targa: str | None = None,
                          biglietto: str | None = None, luogo: str | None = None, descrizione: str | None = None,
                          valore: float | None = None) -> Sinistro:
        """Protocolla un nuovo sinistro (tipo: Autovettura, Autocarro, Moto, Bus, Infortunio); il numero lo assegna il sistema."""
        return e.registra_sinistro(data_evento, nave, tipo, evento, utente, targa, biglietto, luogo, descrizione, valore)

    @mcp.tool(annotations=AGGIORNAMENTO)
    @dominio
    def collega_biglietto_sinistro(protocollo: str, biglietto: str) -> Sinistro:
        """Collega il numero di biglietto a un sinistro che non lo ha (non sostituisce un biglietto già presente)."""
        return e.collega_biglietto(protocollo, biglietto)

    return mcp


def main() -> None:
    avvia(crea_server, "Server MCP ERP", 8767, con_scritture=True)


if __name__ == "__main__":
    main()
