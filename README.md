# PW 26 — Assistente AI di back-office su biglietteria ed ERP

Project Work L-31 (Università Pegaso), Tema 1 – Traccia PW 26:
*Integrazione di AI agent nel sistema informativo di un'impresa: server MCP e harness agentico.*

Impresa simulata: **Golfo Linee Marittime** (compagnia di traghetti fittizia, golfo di Napoli).
Tutti i dati sono **sintetici** (Faker, it_IT): nessun dato personale reale né aziendale riservato. Dei gestionali di
riferimento sono ripresi solo la struttura delle tabelle, le codifiche (causali dei turni, tipi di sinistro) e le regole
di numerazione e di calcolo.

L'assistente lavora per il **back-office interno**: segreteria e amministrazione interrogano in
linguaggio naturale i due sistemi principali dell'impresa, la **biglietteria** e l'**ERP** (turni, contratti, protocollo
sinistri, acquisti), e possono registrare un sinistro o collegargli un biglietto.

## Architettura

```
operatore ──► harness (CLI) ──► modello (Ollama / API compatibile OpenAI)
                 │
                 ├──► server MCP golfo-biglietteria ──► biglietteria.db (sola lettura)
                 └──► server MCP golfo-erp ───────────► erp.db
                          ▲
                 anagrafica comune delle navi (data/raccordo)
```

| Componente | Cartella | Ruolo |
|---|---|---|
| Biglietteria | `src/pw26/biglietteria` | Schema SQLite, generatore di vendite sintetiche (2025–2026), servizi di dominio |
| ERP | `src/pw26/erp` | Schema SQLite, generatore di personale, turni, sinistri e ordini coerenti con le corse, servizi di dominio |
| Raccordo | `src/pw26/integrazione`, `data/raccordo` | Codice comune delle navi tra i due sistemi, con validità nel tempo |
| Server MCP | `src/pw26/mcp_server` | Due server: 5 tool di lettura (biglietteria), 4 di lettura e 2 di scrittura (ERP) |
| Harness | `src/pw26/harness` | Ciclo agentico scritto a mano su più server, HITL, controlli di coerenza, log JSONL, astrazione del modello |
| Scenari | `scenari/` | 18 scenari di test (normali, scritture, anomali) |
| Documentazione | `docs/` | Tool, diagrammi, risultati delle batterie, relazione |

**Il raccordo delle navi.** Biglietteria ed ERP chiamano le navi in modo diverso (id e nome in biglietteria, unità
lavorativa e magazzini nell'ERP). I server traducono verso un codice comune (`ETT`, `LUI`, …) e accettano qualunque
forma del nome: il modello non deve conoscere la corrispondenza tra i sistemi.

## Requisiti

- Python 3.12 o successivo e [uv](https://docs.astral.sh/uv/) per l'ambiente e le dipendenze;
- [Ollama](https://ollama.com) per eseguire il modello in locale, con i modelli usati nelle prove:

  ```bash
  ollama pull qwen3:4b-instruct    # modello predefinito (2,5 GB)
  ollama pull qwen3:1.7b           # modello più piccolo, usato per il confronto
  ```

  In alternativa si può usare un servizio compatibile con le API di OpenAI (vedi [Assistente](#assistente));
- facoltativi: Node.js per MCP Inspector, `gh` per scaricare le basi dati pronte.

I test automatici non richiedono il modello.

## Installazione

```bash
uv sync
uv run python -m pw26.biglietteria.genera     # data/biglietteria.db (~240.000 movimenti, ~10 s)
uv run python -m pw26.erp.genera              # data/erp.db (turni dalle corse, sinistri dai viaggi reali)
uv run pytest -q                              # test (58, senza modello)
```

I generatori usano un seme fisso; per scrivere in un altro percorso: `--db <file>`.

### Basi dati pronte (senza rigenerarle)

Le due basi SQLite generate con il seme fisso sono pubblicate come allegato della release
[`dati-sintetici`](https://github.com/Bunz80/pw26-agente-mcp-v2/releases/tag/dati-sintetici) (zip di circa 20 MB):

```bash
gh release download dati-sintetici -R Bunz80/pw26-agente-mcp-v2 -p pw26-basi-dati-sintetiche.zip
unzip pw26-basi-dati-sintetiche.zip -d data/     # data/biglietteria.db (~100 MB) e data/erp.db (~7 MB)
```

| Base dati | Tabelle (nomi del gestionale di riferimento) | Righe principali |
|---|---|---|
| `biglietteria.db` | porti, tratte, navi e configurazioni, corse, listini (con lo storico dei prezzi), biglietti, IVA per tratta, clienti, targhe, `movimenti_biglietti` con dettagli e pagamenti | 28.890 corse 2025–2026, ~240.000 vendite, ~308.000 righe, ~29.000 targhe |
| `erp.db` | `work_units`, `qualifications`, `users`, `agreements` e voci economiche, `work_codes`, `work_shifts`, `protocols` con contatore annuale, `company_customers`, `warehouses`, `orders`, `order_details` | 180 dipendenti, 61.208 turni, 95 sinistri, 439 ordini |

### Provare i server MCP

Con le basi dati in `data/`, i due server si possono provare con qualsiasi client MCP, senza l'harness.

- **Claude Code**: il file `.mcp.json` nella radice del repository registra `golfo-biglietteria` e `golfo-erp`; basta aprire
  il progetto e approvare i due server.
- **MCP Inspector** (interfaccia web o riga di comando):

  ```bash
  npx @modelcontextprotocol/inspector uv run python -m pw26.mcp_server.erp          # interfaccia web
  npx @modelcontextprotocol/inspector --cli uv run python -m pw26.mcp_server.erp \
      --method tools/call --tool-name cerca_sinistri --tool-arg targa=AA123BB          # una chiamata
  ```

- **Claude Desktop** (`claude_desktop_config.json`), con il percorso del repository:

  ```json
  {"mcpServers": {
    "golfo-biglietteria": {"command": "uv", "args": ["run", "--directory", "/percorso/pw26-agente-mcp-v2", "python", "-m", "pw26.mcp_server.biglietteria"]},
    "golfo-erp": {"command": "uv", "args": ["run", "--directory", "/percorso/pw26-agente-mcp-v2", "python", "-m", "pw26.mcp_server.erp", "--sola-lettura"]}
  }}
  ```

Un client generico non ha la conferma dell'operatore dell'harness: per provare le scritture conviene lavorare su una copia
(`cp data/erp.db /tmp/erp.db` e `PW26_DB_ERP=/tmp/erp.db`) oppure avviare l'ERP con `--sola-lettura`.

### Server MCP

```bash
uv run python -m pw26.mcp_server.biglietteria                    # stdio
uv run python -m pw26.mcp_server.erp --http --porta 8767         # HTTP su http://127.0.0.1:8767/mcp
uv run python -m pw26.mcp_server.erp --http --sola-lettura       # ERP senza tool di scrittura
uv run python -m pw26.mcp_server.documenta                       # rigenera docs/tool.md dagli schemi reali
```

11 tool, documentati in [`docs/tool.md`](docs/tool.md). La logica di dominio è nei moduli `servizi.py`, indipendente
dal protocollo; i server MCP sono adattatori sottili. Il modello non accede mai alle basi dati.

**Sicurezza.** La biglietteria è aperta in sola lettura (`mode=ro`). I server non hanno autenticazione e la conferma
umana sta nell'harness: in HTTP ascoltano di default solo su `127.0.0.1`. Nessun tool gestisce pagamenti o modifica
importi; le uniche scritture sono la protocollazione di un sinistro (numero assegnato dal sistema) e il collegamento di
un biglietto a un sinistro che non lo ha.

### Assistente

```bash
uv run python -m pw26.harness.cli                                       # modello da PW26_MODELLO (default ollama:qwen3:4b-instruct)
uv run python -m pw26.harness.cli --richiesta "quanto abbiamo incassato ieri?"
PW26_MODELLO=openai:<modello> PW26_OPENAI_URL=... PW26_OPENAI_KEY=... uv run python -m pw26.harness.cli
```

La data di riferimento è il 27/11/2026 (`--oggi`). Ogni sessione scrive un log JSONL in `logs/`. Il limite di passi
del ciclo agentico è 12 (`--max-iterazioni`).

Di default l'harness avvia i due server nello stesso processo; per collegarlo a server MCP avviati in HTTP:

```bash
uv run python -m pw26.mcp_server.biglietteria --http          # porta 8766
uv run python -m pw26.mcp_server.erp --http                   # porta 8767
uv run python -m pw26.harness.cli --biglietteria http://127.0.0.1:8766/mcp --erp http://127.0.0.1:8767/mcp
```

| Variabile | Uso | Default |
|---|---|---|
| `PW26_MODELLO` | modello: `ollama:<nome>` oppure `openai:<nome>` | `ollama:qwen3:4b-instruct` |
| `PW26_OLLAMA_URL` | indirizzo di Ollama | `http://127.0.0.1:11434` |
| `PW26_CONTESTO` | finestra di contesto richiesta a Ollama (token) | `8192` |
| `PW26_PENSA` | `1` abilita il ragionamento dei modelli Qwen3 che lo prevedono | `0` |
| `PW26_OPENAI_URL`, `PW26_OPENAI_KEY` | servizio compatibile con le API di OpenAI | – |
| `PW26_DB_BIGLIETTERIA`, `PW26_DB_ERP` | percorso delle basi dati usate dai server | `data/biglietteria.db`, `data/erp.db` |
| `PW26_GUASTI` | tool che simulano un sistema non raggiungibile, separati da virgola (es. `equipaggio`) | – |

Esempi di richieste:

- *ho bisogno del protocollo sinistri del 15/8/26*
- *la targa del sinistro era imbarcata quel giorno? dammi il numero di biglietto* → *collega il biglietto al sinistro*
- *quante persone erano imbarcate sulla corsa delle 8.10 del 15/8/26?*
- *che categoria e che tariffa ha la targa bb333ff?*
- *quanto abbiamo incassato ieri?* → *me lo confronti con il 2025*
- *quanti camion abbiamo portato sulla corsa delle 4.30 di ieri?*
- *quanto ci è costato il personale della nave Etta ad agosto 2026?*

### Scenari

```bash
uv run python -m pw26.harness.scenari --modello ollama:qwen3:4b-instruct
uv run python -m pw26.harness.scenari --modello ollama:qwen3:1.7b --solo S01,S08
```

Il resoconto va in `docs/risultati/<modello>.md` (con il JSON accanto), i log per scenario in `logs/scenari/`; con
`--etichetta <nome>` i file non sovrascrivono le esecuzioni precedenti. Ogni scenario lavora su una copia dell'ERP,
quindi le scritture non modificano `data/erp.db`.

Risultati delle batterie finali: `qwen3:4b-instruct` **18/18**, `qwen3:1.7b` **8/18**
([4B](docs/risultati/ollama_qwen3_4b-instruct.md), [1,7B](docs/risultati/ollama_qwen3_1.7b.md)).

## Documentazione

- Relazione del Project Work: [`docs/relazione/PW26_relazione.pdf`](docs/relazione/PW26_relazione.pdf) (anche in `.docx` e `.md`)
- Tool MCP con schemi ed esempi: [`docs/tool.md`](docs/tool.md)
- Diagrammi UML ed ER: [`docs/diagrammi/`](docs/diagrammi/)
- Schermate: [`docs/screenshot/`](docs/screenshot/)
- Uso di assistenti AI: [`docs/uso-ai.md`](docs/uso-ai.md)

## Regole fissate nel codice

| Grandezza | Definizione |
|---|---|
| Imbarcato | biglietto con check-in eseguito e non annullato |
| Persone | biglietti passeggero (i conducenti compresi, l'equipaggio escluso) |
| Incasso | pagamenti per data di vendita, IVA inclusa, al netto degli storni |
| Confronto | stesse date di calendario dell'altro anno, con nota sui giorni della settimana |
| Costo turno | ore ordinarie × base + eccedenza sulla soglia × straordinario + ore 22–6 × maggiorazione notturna + ore festive × maggiorazione + buono pasto se ≥ 6 h |
| Numero sinistro | `SN-{anno}-{progressivo}` dal contatore annuale, nella stessa transazione dell'inserimento |
