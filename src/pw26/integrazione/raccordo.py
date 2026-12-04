"""Anagrafica comune delle navi: raccordo tra biglietteria ed ERP.

I due gestionali identificano la stessa nave in modo diverso (biglietteria: id_nave 29 "ETTA"; ERP: unità lavorativa 101
"M/N Etta" e i magazzini MAG-ETT e MAG-ETT-2) e non hanno un codice condiviso. Il raccordo assegna a ogni nave un
codice comune (es. ETT) con un periodo di validità, perché una nave può essere venduta o rinominata.

Regola: i server traducono, il modello no. Ogni tool restituisce la nave come {codice, nome} comuni e accetta indifferentemente
il codice comune o un nome in uno qualsiasi dei formati dei gestionali. Il raccordo non appartiene a nessuno dei due
gestionali: è un dato dello strato di integrazione (data/raccordo/*.csv).
"""

from __future__ import annotations

import csv
import re
from dataclasses import dataclass
from datetime import date
from functools import lru_cache
from pathlib import Path

from pydantic import BaseModel

from pw26.config import DATI

CARTELLA = DATI / "raccordo"
PREFISSI = re.compile(r"^(M/N|M\.N\.|MN|MV|M/V|HSC|NAVE)\s+", re.I)


class Nave(BaseModel):
    codice: str
    nome: str


@dataclass(frozen=True)
class VoceNave:
    codice: str
    nome: str
    biglietteria_id_nave: int
    biglietteria_nome: str
    erp_id_unita: int
    erp_codice: str
    erp_nome: str
    valida_dal: date
    valida_al: date | None
    magazzini: tuple[int, ...]

    def valida(self, giorno: date | None) -> bool:
        return giorno is None or (self.valida_dal <= giorno and (self.valida_al is None or giorno <= self.valida_al))

    @property
    def nave(self) -> Nave:
        return Nave(codice=self.codice, nome=self.nome)


def normalizza(testo: str) -> str:
    """'MN Etta' / 'M/N ETTA' / ' etta ' → 'ETTA'."""
    t = PREFISSI.sub("", " ".join(testo.replace("’", "'").split()).upper())
    return re.sub(r"[^A-Z0-9' ]", "", t).strip()


class Raccordo:
    def __init__(self, cartella: Path = CARTELLA) -> None:
        with open(cartella / "magazzini.csv", encoding="utf-8") as f:
            magazzini: dict[str, list[int]] = {}
            for r in csv.DictReader(f, delimiter=";"):
                magazzini.setdefault(r["codice"], []).append(int(r["erp_id_magazzino"]))
        with open(cartella / "navi.csv", encoding="utf-8") as f:
            self.voci = [VoceNave(r["codice"], r["nome"], int(r["biglietteria_id_nave"]), r["biglietteria_nome"], int(r["erp_id_unita"]),
                                  r["erp_codice"], r["erp_nome"], date.fromisoformat(r["valida_dal"]),
                                  date.fromisoformat(r["valida_al"]) if r["valida_al"] else None, tuple(magazzini.get(r["codice"], [])))
                         for r in csv.DictReader(f, delimiter=";")]

    def _una(self, voci: list[VoceNave], giorno: date | None) -> VoceNave | None:
        valide = [v for v in voci if v.valida(giorno)]
        return valide[0] if valide else None

    def da_biglietteria(self, id_nave: int, giorno: date | None = None) -> VoceNave | None:
        return self._una([v for v in self.voci if v.biglietteria_id_nave == id_nave], giorno)

    def da_unita_erp(self, id_unita: int, giorno: date | None = None) -> VoceNave | None:
        return self._una([v for v in self.voci if v.erp_id_unita == id_unita], giorno)

    def da_magazzino_erp(self, id_magazzino: int, giorno: date | None = None) -> VoceNave | None:
        return self._una([v for v in self.voci if id_magazzino in v.magazzini], giorno)

    def risolvi(self, testo: str, giorno: date | None = None) -> VoceNave | None:
        """Codice comune, nome comune o nome/codice di uno dei gestionali (maiuscole e prefissi 'MN', 'HSC' ignorati)."""
        n = normalizza(testo)
        trovate = [v for v in self.voci if n in {v.codice, v.erp_codice, normalizza(v.nome), normalizza(v.biglietteria_nome), normalizza(v.erp_nome)}]
        return self._una(trovate, giorno)

    def cerca_nel_testo(self, testo: str, giorno: date | None = None) -> VoceNave | None:
        """Nave citata in un testo libero (es. il luogo di un sinistro: 'garage della M/N Etta')."""
        t = f" {normalizza(testo)} "
        trovate = [v for v in self.voci if f" {normalizza(v.nome)} " in t]
        return self._una(trovate, giorno)

    def elenco(self) -> list[str]:
        return [f"{v.codice} {v.nome}" for v in self.voci]


@lru_cache(maxsize=1)
def raccordo() -> Raccordo:
    return Raccordo()
