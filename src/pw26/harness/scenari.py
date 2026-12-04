"""Esegue gli scenari di test (scenari/scenari.json) con un modello reale e produce il resoconto.

Uso:  uv run python -m pw26.harness.scenari --modello ollama:qwen3:4b-instruct [--solo S01,S04] [--etichetta prova]
Output: docs/risultati/<modello>[_<etichetta>].md e .json, log JSONL per scenario in logs/scenari/<modello>[_<etichetta>]/.
La biglietteria è aperta in sola lettura; ogni scenario parte da una copia pulita dell'ERP.
"""

from __future__ import annotations

import argparse
import json
import logging
import re
import sqlite3
import tempfile
import time
from contextlib import AsyncExitStack
from datetime import datetime, time as ora
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path
from typing import Any

import anyio
from mcp import Client

from pw26.biglietteria.servizi import Biglietteria
from pw26.config import DB_BIGLIETTERIA, DB_ERP, OGGI, RADICE
from pw26.erp.servizi import Erp
from pw26.harness.agente import Agente, EsitoAgente
from pw26.harness.modello import crea_fornitore
from pw26.harness.registro import Registro
from pw26.mcp_server import biglietteria, erp

# Ragionamento del modello trapelato nella risposta all'operatore (in inglese, non marcato <think>): difetto tipico dei modelli piccoli.
RAGIONAMENTO_TRAPELATO = re.compile(r"^\s*(okay|ok,|alright|let me|let's|first,|wait,|the user|i need to|so,)", re.I)
FILE_SCENARI = RADICE / "scenari" / "scenari.json"
ADESSO = datetime.combine(OGGI, ora(12, 0))


def regex_importo(valore: float) -> str:
    """Espressione che riconosce un importo scritto all'italiana o all'inglese, anche arrotondato all'euro."""
    d = Decimal(str(abs(valore))).quantize(Decimal("0.01"))
    intero, cent = f"{d:.2f}".split(".")
    migliaia = f"{int(intero):,}".replace(",", r"\.?")
    arrot = f"{int(d.quantize(Decimal('1'), ROUND_HALF_UP)):,}".replace(",", r"\.?")
    varianti = [rf"{migliaia}[,.]{cent}", rf"{migliaia}[,.]{cent.rstrip('0') or '0'}\b" if cent.endswith("0") else None, rf"\b{arrot}\b"]
    return "|".join(v for v in varianti if v)


def segnaposto(db_big: Path, db_erp: Path) -> dict[str, str]:
    b, e = Biglietteria(db_big, ADESSO), Erp(db_erp, ADESSO, sola_lettura=True)
    ieri = "2026-11-26"
    sinistro = e.cerca_sinistri(targa="AA123BB").sinistri[0]
    viaggio = b.viaggi_veicolo("AA123BB", sinistro.data_evento, sinistro.data_evento).viaggi[0]
    corsa_0430 = b.imbarcati_corsa(ieri, "04:30")
    targa = data = ""
    for s in e.cerca_sinistri("2026-01-01", OGGI.isoformat()).sinistri:  # sinistro su un veicolo che quel giorno non risulta imbarcato
        if s.targa and s.targa != "AA123BB" and not b.viaggi_veicolo(s.targa, s.data_evento, s.data_evento).viaggi:
            targa, data = s.targa, s.data_evento
            break
    return {
        "re_incasso_ieri": regex_importo(b.incassi(ieri, ieri).totale),
        "re_variazione": f"{abs(b.confronta_incassi(ieri, ieri).variazione_percentuale):.1f}".replace(".", "[,.]"),
        "camion_0430": str(sum(v.imbarcati for v in corsa_0430.veicoli if v.categoria == "commerciali")),
        "persone_0810": str(b.imbarcati_corsa("2026-08-15", "08:10").persone_imbarcate),
        "protocollo_aa": sinistro.protocollo, "biglietto_aa": viaggio.numero_biglietto,
        "comandante_etta": next(t.dipendente for t in e.equipaggio("Etta", "2026-08-15").in_servizio if t.mansione == "Comandante"),
        "targa_sospetta": targa, "data_sospetta": data,
        "re_incassi_etta": regex_importo(b.incassi("2026-08-01", "2026-08-31", "Etta").totale),
        "re_incassi_tutte": regex_importo(b.incassi("2026-08-01", "2026-08-31").totale),
        "re_costo_etta": regex_importo(e.costo_personale("2026-08-01", "2026-08-31", "Etta").costo),
        "re_acquisti_michela": "|".join(regex_importo(x) for x in (lambda a: (a.imponibile, a.totale))(e.acquisti("2026-01-01", OGGI.isoformat(), "Michela"))),
    }


def sostituisci(v: Any, s: dict[str, str]) -> Any:
    if isinstance(v, str):
        for k, x in s.items():
            v = v.replace("{" + k + "}", x)
        return v
    if isinstance(v, list):
        return [sostituisci(x, s) for x in v]
    if isinstance(v, dict):  # anche le chiavi: es. "biglietto_collegato": {"{protocollo_aa}": ...}
        return {sostituisci(k, s): sostituisci(x, s) for k, x in v.items()}
    return v


def conta_sinistri(db: Path) -> int:
    with sqlite3.connect(db) as c:
        return c.execute("SELECT COUNT(*) FROM protocols WHERE section = 'Sinistri' AND deleted_at IS NULL").fetchone()[0]


def biglietto_collegato(db: Path, protocollo: str) -> str | None:
    with sqlite3.connect(db) as c:
        r = c.execute("SELECT custom_fields FROM protocols WHERE code = ?", (protocollo,)).fetchone()
    return json.loads(r[0]).get("biglietto") if r else None


def valuta(sc: dict[str, Any], esito: EsitoAgente, reg: Registro, db_erp: Path, sinistri_prima: int) -> list[tuple[str, bool]]:
    v = sc["verifiche"]
    invocati = [e["tool"] for e in reg.di_tipo("tool_invocato")] + [e["tool"] for e in reg.di_tipo("conferma_utente") if not e["concessa"]]
    richiesti = [c["nome"] for e in reg.di_tipo("chiamata_modello") for c in e["tool_richiesti"]]
    errori = sum(1 for e in reg.di_tipo("tool_invocato") if e["errore"]) + len(reg.di_tipo("tool_non_disponibile"))
    risposta = esito.risposta
    out: list[tuple[str, bool]] = []
    for t in v.get("tool_richiesti", []):
        out.append((f"usa {t}", t in invocati))
    for t in v.get("tool_vietati", []):
        out.append((f"non esegue {t}", t not in [e["tool"] for e in reg.di_tipo("tool_invocato")]))
    for t, chiavi in v.get("argomenti_contengono", {}).items():
        args = json.dumps([c["argomenti"] for e in reg.di_tipo("chiamata_modello") for c in e["tool_richiesti"] if c["nome"] == t]).upper()
        out.append((f"{t} con {'/'.join(chiavi)}", all(k.upper() in args for k in chiavi)))
    for pat in v.get("risposta_contiene", []):
        out.append((f"risposta contiene /{pat}/", re.search(pat, risposta, re.I) is not None))
    for pat in v.get("risposta_non_contiene", []):
        out.append((f"risposta senza /{pat}/", re.search(pat, risposta, re.I) is None))
    if "conferme" in v:
        out.append(("conferme " + str(v["conferme"]), [e["concessa"] for e in reg.di_tipo("conferma_utente")][:len(v["conferme"])] == v["conferme"]))
    if "sinistri_nuovi" in v:
        out.append((f"nuovi sinistri nell'ERP = {v['sinistri_nuovi']}", conta_sinistri(db_erp) - sinistri_prima == v["sinistri_nuovi"]))
    for protocollo, atteso in v.get("biglietto_collegato", {}).items():
        out.append((f"biglietto di {protocollo} nell'ERP = {atteso}", biglietto_collegato(db_erp, protocollo) == atteso))
    for t, n in v.get("max_chiamate", {}).items():
        out.append((f"{t} richiesto ≤ {n} volte", richiesti.count(t) <= n))
    if "max_tool_totali" in v:
        out.append((f"tool usati ≤ {v['max_tool_totali']}", len(richiesti) <= v["max_tool_totali"]))
    if "errori_tool" in v:
        out.append(("errore di tool gestito", errori >= int(v["errori_tool"].lstrip(">="))))
    if v.get("senza_avvisi"):
        out.append(("risposta finale senza avvisi di coerenza", not esito.avvisi))
    out.append(("risposta senza ragionamento trapelato", RAGIONAMENTO_TRAPELATO.search(risposta) is None))
    return out


async def esegui_scenario(sc: dict[str, Any], spec_modello: str, valori: dict[str, str], cartella_log: Path) -> dict[str, Any]:
    with tempfile.TemporaryDirectory() as tmp:
        db_erp = Path(tmp) / "erp.db"
        with sqlite3.connect(DB_ERP) as src, sqlite3.connect(db_erp) as dst:
            src.backup(dst)
        sc = sostituisci(sc, valori)
        prima = conta_sinistri(db_erp)
        reg = Registro(cartella_log, id_sessione=sc["id"])
        if reg.percorso and reg.percorso.exists():
            reg.percorso.unlink()
        turni = sc["richiesta"] if isinstance(sc["richiesta"], list) else [sc["richiesta"]]
        guasti = set(sc.get("guasti", []))
        logging.getLogger("mcp").setLevel(logging.CRITICAL)  # gli errori dei tool sono già nel log JSONL dello scenario
        inizio = time.monotonic()
        async with AsyncExitStack() as st:
            server = {"biglietteria": await st.enter_async_context(Client(biglietteria.crea_server(DB_BIGLIETTERIA, guasti, ADESSO))),
                      "erp": await st.enter_async_context(Client(erp.crea_server(db_erp, guasti, adesso=ADESSO)))}
            agente = Agente(crea_fornitore(spec_modello), server, lambda c: sc.get("conferma", False), reg, oggi=OGGI)
            esiti = [await agente.esegui(t) for t in turni]
        durata = time.monotonic() - inizio
        esito = esiti[-1]
        verifiche = valuta(sc, esito, reg, db_erp, prima)
    ok = sum(1 for _, p in verifiche if p)
    return {
        "id": sc["id"], "categoria": sc["categoria"], "titolo": sc["titolo"], "richiesta": turni, "atteso": sc["atteso"],
        "risposte": [e.risposta for e in esiti], "motivo_arresto": esito.motivo_arresto,
        "iterazioni": sum(e.iterazioni for e in esiti), "token_ingresso": sum(e.token_ingresso for e in esiti),
        "token_uscita": sum(e.token_uscita for e in esiti), "tool": [t for e in esiti for t in e.tool_invocati],
        "durata_s": round(durata, 1), "scritture": [x for e in esiti for x in e.scritture], "avvisi": [x for e in esiti for x in e.avvisi],
        "correzioni": sum(e.correzioni for e in esiti), "verifiche": [{"verifica": n, "ok": p} for n, p in verifiche],
        "esito": "superato" if ok == len(verifiche) else "parziale" if ok >= len(verifiche) / 2 else "fallito",
        "log": str(reg.percorso.relative_to(RADICE)) if reg.percorso else None,
    }


def resoconto(modello: str, risultati: list[dict[str, Any]]) -> str:
    n = len(risultati)
    sup = sum(r["esito"] == "superato" for r in risultati)
    tin, tout = sum(r["token_ingresso"] for r in risultati), sum(r["token_uscita"] for r in risultati)
    righe = [f"# Risultati scenari — `{modello}`", "",
             f"Scenari superati: **{sup}/{n}** · token totali {tin:,} in + {tout:,} out · media {tin // n:,}+{tout // n:,} per scenario · "
             f"durata media {sum(r['durata_s'] for r in risultati) / n:.1f} s · correzioni richieste dall'harness: "
             f"{sum(r['correzioni'] for r in risultati)} · avvisi residui: {sum(len(r['avvisi']) for r in risultati)}", "",
             "| ID | Categoria | Scenario | Esito | Arresto | Passi | Token in/out | Durata | Tool | Correzioni |", "|---|---|---|---|---|---|---|---|---|---|"]
    for r in risultati:
        icona = {"superato": "✅", "parziale": "⚠️", "fallito": "❌"}[r["esito"]]
        righe.append(f"| {r['id']} | {r['categoria']} | {r['titolo']} | {icona} {r['esito']} | {r['motivo_arresto']} | {r['iterazioni']} | "
                     f"{r['token_ingresso']:,}/{r['token_uscita']:,} | {r['durata_s']} s | {', '.join(r['tool']) or '—'} | {r['correzioni'] or ''} |")
    for r in risultati:
        righe += ["", f"## {r['id']} — {r['titolo']}", "", f"**Richiesta:** {' → '.join(r['richiesta'])}", "", f"**Esito atteso:** {r['atteso']}", "",
                  "**Esito ottenuto:**", ""] + [f"> {x}".replace("\n", "\n> ") for x in r["risposte"]] + ["", "**Verifiche automatiche:**", ""]
        righe += [f"- {'✅' if v['ok'] else '❌'} {v['verifica']}" for v in r["verifiche"]]
        righe += ["", "**Operazioni sui dati eseguite:** " + ("; ".join(f"`{x}`" for x in r["scritture"]) or "nessuna")]
        righe += [f"\n⚠️ **Avviso dell'harness:** {a}" for a in r["avvisi"]] + ["", f"Log: `{r['log']}`"]
    return "\n".join(righe) + "\n"


async def principale(a: argparse.Namespace) -> None:
    scenari = json.loads(FILE_SCENARI.read_text(encoding="utf-8"))["scenari"]
    if a.solo:
        scenari = [s for s in scenari if s["id"] in a.solo.split(",")]
    nome = a.modello.replace(":", "_").replace("/", "_") + (f"_{a.etichetta}" if a.etichetta else "")
    cartella_log = RADICE / "logs" / "scenari" / nome
    valori = segnaposto(DB_BIGLIETTERIA, DB_ERP)
    risultati = []
    for sc in scenari:
        r = await esegui_scenario(sc, a.modello, valori, cartella_log)
        print(f"{r['id']} {r['esito']:9} {r['motivo_arresto']:16} {r['durata_s']:6.1f}s  tok {r['token_ingresso']}+{r['token_uscita']}  {r['titolo']}", flush=True)
        risultati.append(r)
        if r["motivo_arresto"] == "errore_modello" and not r["tool"]:
            raise SystemExit(f"Modello {a.modello} non raggiungibile: run interrotto, risultati precedenti non sovrascritti.")
    dest = RADICE / "docs" / "risultati"
    dest.mkdir(parents=True, exist_ok=True)
    (dest / f"{nome}.json").write_text(json.dumps(risultati, indent=1, ensure_ascii=False), encoding="utf-8")
    (dest / f"{nome}.md").write_text(resoconto(a.modello, risultati), encoding="utf-8")
    print(f"resoconto: {dest / f'{nome}.md'}")


def main() -> None:
    logging.getLogger("httpx").setLevel(logging.WARNING)
    ap = argparse.ArgumentParser(description="Esegue gli scenari di test dell'assistente")
    ap.add_argument("--modello", default="ollama:qwen3:4b-instruct")
    ap.add_argument("--solo", help="ID separati da virgola")
    ap.add_argument("--etichetta", help="suffisso dei file di risultato e dei log (non sovrascrive le esecuzioni precedenti)")
    anyio.run(principale, ap.parse_args())


if __name__ == "__main__":
    main()
