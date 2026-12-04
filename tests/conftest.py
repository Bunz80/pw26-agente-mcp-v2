import sqlite3
from pathlib import Path

import pytest

from pw26.biglietteria.genera import costruisci as costruisci_biglietteria
from pw26.erp.genera import costruisci as costruisci_erp


@pytest.fixture(scope="session")
def db_biglietteria(tmp_path_factory: pytest.TempPathFactory) -> Path:
    """Biglietteria ridotta (pochi passeggeri per corsa) per tenere veloci i test; le targhe dimostrative ci sono sempre."""
    return costruisci_biglietteria(tmp_path_factory.mktemp("db") / "biglietteria.db", passeggeri_medi=2, clienti=30, seme=3)


@pytest.fixture(scope="session")
def db_erp_base(db_biglietteria: Path, tmp_path_factory: pytest.TempPathFactory) -> Path:
    return costruisci_erp(tmp_path_factory.mktemp("db") / "erp.db", db_biglietteria, seme=3)


@pytest.fixture
def db_erp(db_erp_base: Path, tmp_path: Path) -> Path:
    """Copia isolata dell'ERP per i test che scrivono."""
    dest = tmp_path / "erp.db"
    with sqlite3.connect(db_erp_base) as src, sqlite3.connect(dest) as dst:
        src.backup(dst)
    return dest


@pytest.fixture
def anyio_backend() -> str:
    return "asyncio"
