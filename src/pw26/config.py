"""Costanti condivise: data di riferimento dei dati sintetici e percorsi."""

from __future__ import annotations

from datetime import date, datetime, time
from pathlib import Path

RADICE = Path(__file__).resolve().parents[2]
DATI = RADICE / "data"
OGGI = date(2026, 11, 27)  # "oggi" dei dati sintetici: le corse precedenti sono partite, le successive in vendita
ADESSO = datetime.combine(OGGI, time(12, 0))
DB_BIGLIETTERIA = DATI / "biglietteria.db"
DB_ERP = DATI / "erp.db"
