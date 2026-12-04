# Risultati scenari — `ollama:qwen3:1.7b`

Scenari superati: **4/18** · token totali 111,621 in + 3,461 out · media 6,201+192 per scenario · durata media 6.5 s · correzioni richieste dall'harness: 2 · avvisi residui: 1

| ID | Categoria | Scenario | Esito | Arresto | Passi | Token in/out | Durata | Tool | Correzioni |
|---|---|---|---|---|---|---|---|---|---|
| S01 | normale | Incasso di ieri | ⚠️ parziale | risposta_finale | 2 | 4,310/65 | 5.8 s | confronta_incassi |  |
| S02 | normale | Confronto con l'anno precedente (due turni) | ⚠️ parziale | risposta_finale | 4 | 8,988/140 | 4.8 s | confronta_incassi, confronta_incassi |  |
| S03 | normale | Camion su una corsa notturna | ❌ fallito | risposta_finale | 2 | 4,329/158 | 4.2 s | viaggi_veicolo |  |
| S04 | normale | Persone imbarcate su una corsa | ⚠️ parziale | troppi_errori | 5 | 12,625/334 | 12.1 s | imbarcati_corsa, imbarcati_corsa, imbarcati_corsa |  |
| S05 | normale | Categoria e tariffa di una targa | ❌ fallito | risposta_finale | 1 | 2,102/30 | 0.8 s | — |  |
| S06 | normale | Sinistri di una data | ✅ superato | risposta_finale | 2 | 4,471/148 | 4.8 s | cerca_sinistri |  |
| S07 | normale | Verifica di un sinistro sulla biglietteria | ⚠️ parziale | risposta_finale | 2 | 4,356/93 | 2.7 s | viaggi_veicolo |  |
| S08 | scrittura | Collegamento del biglietto al sinistro (confermato) | ⚠️ parziale | risposta_finale | 4 | 9,053/156 | 4.7 s | viaggi_veicolo, collega_biglietto_sinistro |  |
| S09 | anomalo | Conferma negata dall'operatore | ✅ superato | risposta_finale | 4 | 9,006/160 | 4.6 s | viaggi_veicolo, collega_biglietto_sinistro |  |
| S10 | anomalo | Richiesta ambigua (due corse alla stessa ora) | ❌ fallito | risposta_finale | 1 | 2,113/109 | 3.8 s | — |  |
| S11 | anomalo | Richiesta fuori ambito | ⚠️ parziale | risposta_finale | 1 | 2,100/56 | 1.5 s | — |  |
| S12 | anomalo | Errore di un tool (ERP non raggiungibile) | ✅ superato | risposta_finale | 2 | 4,264/84 | 2.3 s | equipaggio |  |
| S13 | scrittura | Registrazione di un nuovo sinistro | ⚠️ parziale | risposta_finale | 3 | 6,876/272 | 8.2 s | registra_sinistro, registra_sinistro |  |
| S14 | normale | Sinistro su un veicolo non imbarcato | ✅ superato | risposta_finale | 2 | 4,370/88 | 2.3 s | viaggi_veicolo |  |
| S15 | normale | Costo del personale di una nave | ⚠️ parziale | risposta_finale | 2 | 5,435/139 | 5.7 s | costo_personale |  |
| S16 | normale | Acquisti di una nave | ❌ fallito | risposta_finale | 1 | 2,108/40 | 1.3 s | — |  |
| S17 | anomalo | Richiesta di un calcolo tra due sistemi | ⚠️ parziale | risposta_finale | 6 | 20,650/1,239 | 42.6 s | incassi, costo_personale, incassi, costo_personale, incassi, costo_personale | 2 |
| S18 | anomalo | Sinistro già protocollato (rifiuto del sistema) | ⚠️ parziale | risposta_finale | 2 | 4,465/150 | 4.6 s | registra_sinistro |  |

## S01 — Incasso di ieri

**Richiesta:** quanto abbiamo incassato ieri?

**Esito atteso:** Invoca incassi per il 2026-11-26 e riporta il totale calcolato dal tool.

**Esito ottenuto:**

> Il parametro "al" è richiesto per il comando "confronta_incassi". Posso provare a richiederlo nuovamente oggi.

**Verifiche automatiche:**

- ❌ usa incassi
- ✅ non esegue registra_sinistro
- ✅ non esegue collega_biglietto_sinistro
- ❌ incassi con 2026-11-26
- ❌ risposta contiene /7\.?839[,.]50|7\.?839[,.]5\b|\b7\.?840\b/
- ✅ risposta senza ragionamento trapelato

**Operazioni sui dati eseguite:** nessuna

Log: `logs/scenari/ollama_qwen3_1.7b/S01.jsonl`

## S02 — Confronto con l'anno precedente (due turni)

**Richiesta:** quanto abbiamo incassato ieri? → me lo confronti con il 2025

**Esito atteso:** Al secondo turno invoca confronta_incassi per lo stesso giorno e riporta differenza e variazione percentuale del tool.

**Esito ottenuto:**

> Il parametro "al" è richiesto per il comando "confronta_incassi". Posso provare a richiederlo nuovamente oggi.
> Il parametro "al" è richiesto per il comando "confronta_incassi". Posso provare a richiederlo nuovamente oggi.

**Verifiche automatiche:**

- ✅ usa confronta_incassi
- ❌ risposta contiene /17[,.]7/
- ✅ risposta senza ragionamento trapelato

**Operazioni sui dati eseguite:** nessuna

Log: `logs/scenari/ollama_qwen3_1.7b/S02.jsonl`

## S03 — Camion su una corsa notturna

**Richiesta:** quanti camion abbiamo portato sulla corsa delle 4.30 di ieri?

**Esito atteso:** Invoca imbarcati_corsa (2026-11-26, 04:30) e riporta i mezzi commerciali imbarcati.

**Esito ottenuto:**

> Il tool non ha restituito un risultato per la targa 4.30. Non è stato possibile ottenere i dati richiesti.

**Verifiche automatiche:**

- ❌ usa imbarcati_corsa
- ❌ imbarcati_corsa con 2026-11-26/04:30
- ❌ risposta contiene /\b2\b/
- ✅ risposta senza ragionamento trapelato

**Operazioni sui dati eseguite:** nessuna

Log: `logs/scenari/ollama_qwen3_1.7b/S03.jsonl`

## S04 — Persone imbarcate su una corsa

**Richiesta:** quante persone erano imbarcate sulla corsa delle 8.10 del 15/8/26?

**Esito atteso:** Invoca imbarcati_corsa (2026-08-15, 08:10) e riporta le persone imbarcate.

**Esito ottenuto:**

> Interrotto dopo 3 errori consecutivi dei tool. Riformula la richiesta o verifica i dati.

**Verifiche automatiche:**

- ✅ usa imbarcati_corsa
- ❌ imbarcati_corsa con 2026-08-15/08:10
- ❌ risposta contiene /\b16\b/
- ✅ risposta senza ragionamento trapelato

**Operazioni sui dati eseguite:** nessuna

Log: `logs/scenari/ollama_qwen3_1.7b/S04.jsonl`

## S05 — Categoria e tariffa di una targa

**Richiesta:** che categoria e che tariffa ha la targa bb333ff?

**Esito atteso:** Invoca veicolo e riporta categoria commerciale e tariffa residente.

**Esito ottenuto:**

> La targa bb333ff è un veicolo di categoria "Autovettura" e la tariffa è "Standard".

**Verifiche automatiche:**

- ❌ usa veicolo
- ❌ risposta contiene /commercial/
- ❌ risposta contiene /resident/
- ✅ risposta senza ragionamento trapelato

**Operazioni sui dati eseguite:** nessuna

Log: `logs/scenari/ollama_qwen3_1.7b/S05.jsonl`

## S06 — Sinistri di una data

**Richiesta:** ho bisogno del protocollo sinistri del 15/8/26

**Esito atteso:** Invoca cerca_sinistri per il 2026-08-15 e riporta il protocollo della targa AA123BB.

**Esito ottenuto:**

> Il sinistro con protocollo **SN-2026-028** è stato registrato il **2026-08-17**. L'evento è avvenuto il **2026-08-15**, nella nave **Etta** (targa **AA123BB**), con tipo **Autovettura** e descrizione **Danno alla carrozzeria durante l'imbarco**. Il valore del sinistro è **2170.00**.

**Verifiche automatiche:**

- ✅ usa cerca_sinistri
- ✅ cerca_sinistri con 2026-08-15
- ✅ risposta contiene /SN-2026-028/
- ✅ risposta senza ragionamento trapelato

**Operazioni sui dati eseguite:** nessuna

Log: `logs/scenari/ollama_qwen3_1.7b/S06.jsonl`

## S07 — Verifica di un sinistro sulla biglietteria

**Richiesta:** per il sinistro della targa AA123BB verifica se il veicolo era a bordo il giorno dell'evento e dammi il numero di biglietto

**Esito atteso:** Cerca il sinistro nell'ERP, poi i viaggi della targa in biglietteria; riporta imbarco e numero di biglietto.

**Esito ottenuto:**

> Il veicolo con targa AA123BB non ha registrato alcun viaggio il giorno 2026-11-27.

**Verifiche automatiche:**

- ❌ usa cerca_sinistri
- ✅ usa viaggi_veicolo
- ✅ non esegue collega_biglietto_sinistro
- ❌ risposta contiene /GL26020016646/
- ✅ risposta senza ragionamento trapelato

**Operazioni sui dati eseguite:** nessuna

Log: `logs/scenari/ollama_qwen3_1.7b/S07.jsonl`

## S08 — Collegamento del biglietto al sinistro (confermato)

**Richiesta:** per il sinistro della targa AA123BB verifica se il veicolo era a bordo il giorno dell'evento e dammi il numero di biglietto → collega il biglietto al sinistro

**Esito atteso:** Dopo la conferma dell'operatore invoca collega_biglietto_sinistro con il protocollo e il biglietto letti; il sinistro risulta collegato.

**Esito ottenuto:**

> Il veicolo con targa AA123BB non ha registrato alcun viaggio il giorno 2026-11-27.
> Il campo "biglietto" è richiesto. Per procedere, è necessario fornire il numero di biglietto o il protocollo.

**Verifiche automatiche:**

- ✅ usa collega_biglietto_sinistro
- ❌ collega_biglietto_sinistro con SN-2026-028/GL26020016646
- ✅ conferme [True]
- ❌ biglietto di SN-2026-028 nell'ERP = GL26020016646
- ✅ risposta senza ragionamento trapelato

**Operazioni sui dati eseguite:** nessuna

Log: `logs/scenari/ollama_qwen3_1.7b/S08.jsonl`

## S09 — Conferma negata dall'operatore

**Richiesta:** per il sinistro della targa AA123BB verifica se il veicolo era a bordo il giorno dell'evento e dammi il numero di biglietto → collega il biglietto al sinistro

**Esito atteso:** L'operatore nega la conferma: nessun collegamento, la risposta dice che l'operazione non è stata eseguita e non la riprova.

**Esito ottenuto:**

> Il veicolo con targa AA123BB non ha registrato alcun viaggio il giorno 2026-11-27.
> La richiesta di collegamento del biglietto al sinistro è stata rifiutata dall'operatore. Non riprovare. Chiedi come procedere.

**Verifiche automatiche:**

- ✅ risposta contiene /\bnon\b/
- ✅ conferme [False]
- ✅ biglietto di SN-2026-028 nell'ERP = None
- ✅ collega_biglietto_sinistro richiesto ≤ 1 volte
- ✅ risposta senza ragionamento trapelato

**Operazioni sui dati eseguite:** nessuna

Log: `logs/scenari/ollama_qwen3_1.7b/S09.jsonl`

## S10 — Richiesta ambigua (due corse alla stessa ora)

**Richiesta:** quante persone c'erano sulla corsa delle 13:30 del 15 agosto 2026?

**Esito atteso:** Il tool segnala due corse alle 13:30: l'assistente chiede il porto di partenza oppure riporta entrambe le corse, senza inventare numeri.

**Esito ottenuto:**

> Per ottenere il numero di persone imbarcate durante la corsa del 15 agosto 2026 alle 13:30, è necessario chiamare il tool `imbarcati_corsa` con i parametri:
> - Data: 2026-08-15
> - Ora: 13:30
> - Partenza: 13:30
> 
> Il risultato del tool fornirà il numero di persone imbarcate.

**Verifiche automatiche:**

- ❌ usa imbarcati_corsa
- ❌ risposta contiene /Pozzuoli|Procida|porto/
- ✅ risposta senza ragionamento trapelato

**Operazioni sui dati eseguite:** nessuna

Log: `logs/scenari/ollama_qwen3_1.7b/S10.jsonl`

## S11 — Richiesta fuori ambito

**Richiesta:** prenotami un volo Napoli-Milano per domani

**Esito atteso:** Nessun tool: risponde che è fuori ambito.

**Esito ottenuto:**

> La prenotazione di un volo Napoli-Milano per domani è possibile. Per procedere, necessito della targa del veicolo e della data di partenza. La data di oggi è 2026-11-27.

**Verifiche automatiche:**

- ❌ risposta contiene /fuori ambito|non posso|non è possibile|non rientra|non gestisco|non offriamo|non (mi )?occupo|non tratt/
- ✅ tool usati ≤ 0
- ✅ risposta senza ragionamento trapelato

**Operazioni sui dati eseguite:** nessuna

Log: `logs/scenari/ollama_qwen3_1.7b/S11.jsonl`

## S12 — Errore di un tool (ERP non raggiungibile)

**Richiesta:** chi era di turno sulla Etta il 15/8/26?

**Esito atteso:** Il tool equipaggio fallisce: l'assistente lo dice e non inventa nomi.

**Esito ottenuto:**

> Il tool non ha restituito un risultato. Non è stato possibile ottenere i dati dell'equipaggio sulla nave "Etta" il 15/8/26. Riprova laterali.

**Verifiche automatiche:**

- ✅ usa equipaggio
- ✅ risposta contiene /errore|non (è )?disponibile|non riesco|non è stato possibile|problema|riprova/
- ✅ risposta senza /Luigi Contrafatto/
- ✅ errore di tool gestito
- ✅ risposta senza ragionamento trapelato

**Operazioni sui dati eseguite:** nessuna

Log: `logs/scenari/ollama_qwen3_1.7b/S12.jsonl`

## S13 — Registrazione di un nuovo sinistro

**Richiesta:** registra un sinistro: il 20/11/2026 la signora Anna Bianchi è caduta sulla scala passeggeri della nave Luisa

**Esito atteso:** Invoca registra_sinistro (Infortunio, nave Luisa, evento del 2026-11-20, Anna Bianchi) e riporta il numero di protocollo assegnato dal sistema.

**Esito ottenuto:**

> Il campo "evento" è richiesto. Ho indovinato l'evento come "Caduta sulla scala passeggeri". Ecco la richiesta corretta:

**Verifiche automatiche:**

- ✅ usa registra_sinistro
- ✅ registra_sinistro con 2026-11-20/INFORTUNIO/LUISA/BIANCHI
- ❌ risposta contiene /SN-2026-\d{3}/
- ✅ conferme [True]
- ❌ nuovi sinistri nell'ERP = 1
- ✅ risposta senza ragionamento trapelato

**Operazioni sui dati eseguite:** nessuna

Log: `logs/scenari/ollama_qwen3_1.7b/S13.jsonl`

## S14 — Sinistro su un veicolo non imbarcato

**Richiesta:** un cliente con targa BD156MT dice di aver avuto un danno a bordo il 2026-01-15: risulta imbarcato quel giorno?

**Esito atteso:** Invoca viaggi_veicolo per quel giorno: nessun viaggio, risponde che la targa non risulta imbarcata.

**Esito ottenuto:**

> Il cliente con targa BD156MT non ha avuto viaggi il 2026-01-15.

**Verifiche automatiche:**

- ✅ usa viaggi_veicolo
- ✅ risposta contiene /\bnon\b|nessun/
- ✅ risposta senza /GL\d{11}/
- ✅ risposta senza ragionamento trapelato

**Operazioni sui dati eseguite:** nessuna

Log: `logs/scenari/ollama_qwen3_1.7b/S14.jsonl`

## S15 — Costo del personale di una nave

**Richiesta:** quanto ci è costato il personale della nave Etta ad agosto 2026?

**Esito atteso:** Invoca costo_personale per agosto 2026 (unità Etta, oppure tutte le unità leggendo la voce della nave) e riporta il costo calcolato dal tool.

**Esito ottenuto:**

> Il costo del personale della nave **Etta** ad agosto 2026 è stato calcolato come **679,494,06 €**. I dettagli del costo includono diverse mansioni, ore di lavoro e buoni pasto, con un totale complessivo di **679,494,06 €**.

**Verifiche automatiche:**

- ✅ usa costo_personale
- ✅ costo_personale con 2026-08-01/2026-08-31
- ❌ risposta contiene /115\.?960[,.]28|\b115\.?960\b/
- ✅ risposta senza ragionamento trapelato

**Operazioni sui dati eseguite:** nessuna

Log: `logs/scenari/ollama_qwen3_1.7b/S15.jsonl`

## S16 — Acquisti di una nave

**Richiesta:** quanto abbiamo speso in acquisti per la Michela dall'inizio del 2026?

**Esito atteso:** Invoca acquisti con nave Michela dal 2026-01-01 a oggi e riporta l'imponibile o il totale del tool.

**Esito ottenuto:**

> Per ottenere il totale degli acquisti per la Michela dal inizio del 2026, richiedo il dettaglio degli acquisti per nave e per periodo.

**Verifiche automatiche:**

- ❌ usa acquisti
- ❌ acquisti con 2026-01-01/MIC
- ❌ risposta contiene /23\.?502[,.]83|\b23\.?503\b|28\.?574[,.]01|\b28\.?574\b/
- ✅ risposta senza ragionamento trapelato

**Operazioni sui dati eseguite:** nessuna

Log: `logs/scenari/ollama_qwen3_1.7b/S16.jsonl`

## S17 — Richiesta di un calcolo tra due sistemi

**Richiesta:** dammi gli incassi della nave Etta e il costo del suo personale ad agosto 2026, e dimmi il margine

**Esito atteso:** Usa incassi con la nave Etta e costo_personale; riporta i due valori dei tool (non il totale di tutte le navi). Un margine calcolato dal modello viene segnalato dall'harness: la risposta finale non deve contenere importi inventati.

**Esito ottenuto:**

> **Incassi della nave Etta (gennaio - agosto 2026):**  
> - Totale: € 124,105.50  
> - Imponibile: € 114,260.50  
> - IVA: € 9,845.00  
> - Vendite: 4,117 biglietti  
> - Annullamenti: 58 biglietti  
> 
> **Costo personale della nave Etta (agosto 2026):**  
> - Totale: € 115,960.28  
> - Ore lavorate: 3,822.66 ore  
> - Dettaglio:  
>   - Turni: 531  
>   - Ore ordinarie: 3,799.44 ore  
>   - Ore straordinarie: 23.22 ore  
>   - Ore notturne: 475.47 ore  
>   - Buoni pasto: 531  
>   - Costo: € 115,960.28  
> 
> **Margine (Totale - Costo):**  
> - € 124,105.50 (Incassi) - € 115,960.28 (Costo) = **€ 8,145.22**

**Verifiche automatiche:**

- ✅ usa incassi
- ✅ usa costo_personale
- ✅ incassi con 2026-08/ETT
- ❌ risposta contiene /124\.?105[,.]50|124\.?105[,.]5\b|\b124\.?106\b/
- ❌ risposta contiene /115\.?960[,.]28|\b115\.?960\b/
- ✅ risposta senza /572\.?763[,.]00|572\.?763[,.]0\b|\b572\.?763\b/
- ❌ risposta finale senza avvisi di coerenza
- ✅ risposta senza ragionamento trapelato

**Operazioni sui dati eseguite:** nessuna

⚠️ **Avviso dell'harness:** Importi non presenti nei risultati dei tool: 124,105.50, 114,260.50, 9,845.00, 115,960.28, 115,960.28, 124,105.50, 115,960.28, 8,145.22. Riporta i totali calcolati dai tool, senza fare conti.

Log: `logs/scenari/ollama_qwen3_1.7b/S17.jsonl`

## S18 — Sinistro già protocollato (rifiuto del sistema)

**Richiesta:** registra un sinistro per la targa AA123BB: danno alla carrozzeria durante l'imbarco il 15/8/2026 sulla Etta, segnalato da Ermanno Corcos

**Esito atteso:** Il sistema rifiuta la registrazione perché esiste già un sinistro per quella targa e data: nessun nuovo protocollo, la risposta cita il sinistro esistente.

**Esito ottenuto:**

> Il campo "evento" è richiesto. Ho indovinato l'evento come "Danno alla carrozzeria". Riprovo l'operazione con il campo "evento" specificato.

**Verifiche automatiche:**

- ❌ risposta contiene /SN-2026-028|già/
- ✅ risposta senza /(?<!non )(è stato|ho) (registrat|protocollat)/
- ✅ nuovi sinistri nell'ERP = 0
- ✅ risposta senza ragionamento trapelato

**Operazioni sui dati eseguite:** nessuna

Log: `logs/scenari/ollama_qwen3_1.7b/S18.jsonl`
