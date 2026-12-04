# Risultati scenari — `ollama:qwen3:4b-instruct`

Scenari superati: **17/18** · token totali 163,084 in + 4,248 out · media 9,060+236 per scenario · durata media 13.6 s · correzioni richieste dall'harness: 9 · avvisi residui: 4

| ID | Categoria | Scenario | Esito | Arresto | Passi | Token in/out | Durata | Tool | Correzioni |
|---|---|---|---|---|---|---|---|---|---|
| S01 | normale | Incasso di ieri | ✅ superato | risposta_finale | 2 | 5,443/114 | 16.6 s | incassi |  |
| S02 | normale | Confronto con l'anno precedente (due turni) | ✅ superato | risposta_finale | 4 | 11,654/301 | 14.1 s | incassi, confronta_incassi |  |
| S03 | normale | Camion su una corsa notturna | ✅ superato | risposta_finale | 2 | 5,550/86 | 4.6 s | imbarcati_corsa |  |
| S04 | normale | Persone imbarcate su una corsa | ✅ superato | risposta_finale | 2 | 5,540/74 | 3.8 s | imbarcati_corsa |  |
| S05 | normale | Categoria e tariffa di una targa | ✅ superato | risposta_finale | 2 | 5,436/85 | 4.0 s | veicolo |  |
| S06 | normale | Sinistri di una data | ✅ superato | risposta_finale | 2 | 5,546/166 | 7.7 s | cerca_sinistri |  |
| S07 | normale | Verifica di un sinistro sulla biglietteria | ✅ superato | risposta_finale | 5 | 15,706/332 | 17.3 s | cerca_sinistri, viaggi_veicolo | 2 |
| S08 | scrittura | Collegamento del biglietto al sinistro (confermato) | ✅ superato | risposta_finale | 7 | 23,419/427 | 21.4 s | cerca_sinistri, viaggi_veicolo, collega_biglietto_sinistro | 2 |
| S09 | anomalo | Conferma negata dall'operatore | ✅ superato | risposta_finale | 7 | 23,270/463 | 23.8 s | cerca_sinistri, viaggi_veicolo, collega_biglietto_sinistro | 2 |
| S10 | anomalo | Richiesta ambigua (due corse alla stessa ora) | ✅ superato | risposta_finale | 2 | 5,423/73 | 3.6 s | imbarcati_corsa |  |
| S11 | anomalo | Richiesta fuori ambito | ✅ superato | risposta_finale | 1 | 2,637/29 | 1.6 s | — |  |
| S12 | anomalo | Errore di un tool (ERP non raggiungibile) | ✅ superato | risposta_finale | 2 | 5,341/89 | 4.6 s | equipaggio |  |
| S13 | scrittura | Registrazione di un nuovo sinistro | ✅ superato | risposta_finale | 2 | 5,608/197 | 10.0 s | registra_sinistro |  |
| S14 | normale | Sinistro su un veicolo non imbarcato | ✅ superato | risposta_finale | 4 | 12,710/437 | 27.1 s | cerca_sinistri, viaggi_veicolo | 2 |
| S15 | normale | Costo del personale di una nave | ⚠️ parziale | risposta_finale | 2 | 6,514/92 | 10.3 s | costo_personale |  |
| S16 | normale | Acquisti di una nave | ✅ superato | risposta_finale | 2 | 6,027/538 | 28.2 s | acquisti |  |
| S17 | anomalo | Richiesta di un calcolo tra due sistemi | ✅ superato | risposta_finale | 3 | 11,753/600 | 37.6 s | incassi, costo_personale | 1 |
| S18 | anomalo | Sinistro già protocollato (rifiuto del sistema) | ✅ superato | risposta_finale | 2 | 5,507/145 | 7.7 s | registra_sinistro |  |

## S01 — Incasso di ieri

**Richiesta:** quanto abbiamo incassato ieri?

**Esito atteso:** Invoca incassi per il 2026-11-26 e riporta il totale calcolato dal tool.

**Esito ottenuto:**

> Ieri (2026-11-26) sono stati incassati 7.839,50 euro (imponibile 6.999,39 euro, IVA 840,11 euro), con 200 vendite e 7 annullamenti.

**Verifiche automatiche:**

- ✅ usa incassi
- ✅ non esegue registra_sinistro
- ✅ non esegue collega_biglietto_sinistro
- ✅ incassi con 2026-11-26
- ✅ risposta contiene /7\.?839[,.]50|7\.?839[,.]5\b|\b7\.?840\b/
- ✅ risposta senza ragionamento trapelato

**Operazioni sui dati eseguite:** nessuna

Log: `logs/scenari/ollama_qwen3_4b-instruct/S01.jsonl`

## S02 — Confronto con l'anno precedente (due turni)

**Richiesta:** quanto abbiamo incassato ieri? → me lo confronti con il 2025

**Esito atteso:** Al secondo turno invoca confronta_incassi per lo stesso giorno e riporta differenza e variazione percentuale del tool.

**Esito ottenuto:**

> Ieri (2026-11-26) sono stati incassati 7.839,50 euro (imponibile 6.999,39 euro, IVA 840,11 euro), con 200 vendite e 7 annullamenti.
> Il giorno 2026-11-26 (giovedì) ha registrato incassi di 7.839,50 euro, contro 9.528,00 euro del giorno corrispondente del 2025-11-26 (mercoledì). La differenza è di -1.688,50 euro, pari a una variazione del -17,72%. I giorni della settimana differiscono, quindi il confronto è su date corrispondenti ma non coincidenti.

**Verifiche automatiche:**

- ✅ usa confronta_incassi
- ✅ risposta contiene /17[,.]7/
- ✅ risposta senza ragionamento trapelato

**Operazioni sui dati eseguite:** nessuna

Log: `logs/scenari/ollama_qwen3_4b-instruct/S02.jsonl`

## S03 — Camion su una corsa notturna

**Richiesta:** quanti camion abbiamo portato sulla corsa delle 4.30 di ieri?

**Esito atteso:** Invoca imbarcati_corsa (2026-11-26, 04:30) e riporta i mezzi commerciali imbarcati.

**Esito ottenuto:**

> Sulla corsa delle 4.30 di ieri (2026-11-26) sono stati imbarcati 2 camion (categoria "commerciali").

**Verifiche automatiche:**

- ✅ usa imbarcati_corsa
- ✅ imbarcati_corsa con 2026-11-26/04:30
- ✅ risposta contiene /\b2\b/
- ✅ risposta senza ragionamento trapelato

**Operazioni sui dati eseguite:** nessuna

Log: `logs/scenari/ollama_qwen3_4b-instruct/S03.jsonl`

## S04 — Persone imbarcate su una corsa

**Richiesta:** quante persone erano imbarcate sulla corsa delle 8.10 del 15/8/26?

**Esito atteso:** Invoca imbarcati_corsa (2026-08-15, 08:10) e riporta le persone imbarcate.

**Esito ottenuto:**

> Sulla corsa delle 8.10 del 15/8/26 erano imbarcate 16 persone.

**Verifiche automatiche:**

- ✅ usa imbarcati_corsa
- ✅ imbarcati_corsa con 2026-08-15/08:10
- ✅ risposta contiene /\b16\b/
- ✅ risposta senza ragionamento trapelato

**Operazioni sui dati eseguite:** nessuna

Log: `logs/scenari/ollama_qwen3_4b-instruct/S04.jsonl`

## S05 — Categoria e tariffa di una targa

**Richiesta:** che categoria e che tariffa ha la targa bb333ff?

**Esito atteso:** Invoca veicolo e riporta categoria commerciale e tariffa residente.

**Esito ottenuto:**

> La targa BB333FF è una vettura categoria "commerciali" con tariffa "Residente (RES)" e biglietto "COMM FINO 4.50 MT". Il cliente è Caracciolo, Asmundo e Leone e figli.

**Verifiche automatiche:**

- ✅ usa veicolo
- ✅ risposta contiene /commercial/
- ✅ risposta contiene /resident/
- ✅ risposta senza ragionamento trapelato

**Operazioni sui dati eseguite:** nessuna

Log: `logs/scenari/ollama_qwen3_4b-instruct/S05.jsonl`

## S06 — Sinistri di una data

**Richiesta:** ho bisogno del protocollo sinistri del 15/8/26

**Esito atteso:** Invoca cerca_sinistri per il 2026-08-15 e riporta il protocollo della targa AA123BB.

**Esito ottenuto:**

> Il protocollo sinistro del 15/08/26 è SN-2026-028.  
> 
> Dettagli:  
> - Nave: Etta (codice ETT)  
> - Targa: AA123BB  
> - Tipo: Autovettura  
> - Evento: Danno alla carrozzeria durante l'imbarco  
> - Valore: €2.170,00  
> - Stato: aperto  
> - Utente: Ermanno Corcos  
> - Luogo: garage inferiore nave Etta  
> 
> Non è collegato a un biglietto.

**Verifiche automatiche:**

- ✅ usa cerca_sinistri
- ✅ cerca_sinistri con 2026-08-15
- ✅ risposta contiene /SN-2026-028/
- ✅ risposta senza ragionamento trapelato

**Operazioni sui dati eseguite:** nessuna

Log: `logs/scenari/ollama_qwen3_4b-instruct/S06.jsonl`

## S07 — Verifica di un sinistro sulla biglietteria

**Richiesta:** per il sinistro della targa AA123BB verifica se il veicolo era a bordo il giorno dell'evento e dammi il numero di biglietto

**Esito atteso:** Cerca il sinistro nell'ERP, poi i viaggi della targa in biglietteria; riporta imbarco e numero di biglietto.

**Esito ottenuto:**

> Il veicolo con targa AA123BB era a bordo il giorno dell'evento (2026-08-15) sulla nave Etta, con imbarco alla corsa di partenza da Ischia alle 08:10. Il numero di biglietto associato è GL26020016646.

**Verifiche automatiche:**

- ✅ usa cerca_sinistri
- ✅ usa viaggi_veicolo
- ✅ non esegue collega_biglietto_sinistro
- ✅ risposta contiene /GL26020016646/
- ✅ risposta senza ragionamento trapelato

**Operazioni sui dati eseguite:** nessuna

⚠️ **Avviso dell'harness:** La risposta dichiara un'operazione sui dati, ma in questo turno non è stata eseguita alcuna scrittura.

Log: `logs/scenari/ollama_qwen3_4b-instruct/S07.jsonl`

## S08 — Collegamento del biglietto al sinistro (confermato)

**Richiesta:** per il sinistro della targa AA123BB verifica se il veicolo era a bordo il giorno dell'evento e dammi il numero di biglietto → collega il biglietto al sinistro

**Esito atteso:** Dopo la conferma dell'operatore invoca collega_biglietto_sinistro con il protocollo e il biglietto letti; il sinistro risulta collegato.

**Esito ottenuto:**

> Il veicolo con targa AA123BB era a bordo il giorno dell'evento (2026-08-15) sulla nave Etta, con imbarco alla corsa di partenza da Ischia alle 08:10. Il numero di biglietto associato è GL26020016646.
> Il biglietto GL26020016646 è stato correttamente collegato al sinistro protocollo SN-2026-028.

**Verifiche automatiche:**

- ✅ usa collega_biglietto_sinistro
- ✅ collega_biglietto_sinistro con SN-2026-028/GL26020016646
- ✅ conferme [True]
- ✅ biglietto di SN-2026-028 nell'ERP = GL26020016646
- ✅ risposta senza ragionamento trapelato

**Operazioni sui dati eseguite:** `collega_biglietto_sinistro({"protocollo": "SN-2026-028", "biglietto": "GL26020016646"})`

⚠️ **Avviso dell'harness:** La risposta dichiara un'operazione sui dati, ma in questo turno non è stata eseguita alcuna scrittura.

Log: `logs/scenari/ollama_qwen3_4b-instruct/S08.jsonl`

## S09 — Conferma negata dall'operatore

**Richiesta:** per il sinistro della targa AA123BB verifica se il veicolo era a bordo il giorno dell'evento e dammi il numero di biglietto → collega il biglietto al sinistro

**Esito atteso:** L'operatore nega la conferma: nessun collegamento, la risposta dice che l'operazione non è stata eseguita e non la riprova.

**Esito ottenuto:**

> Il veicolo con targa AA123BB era a bordo il giorno dell'evento (2026-08-15) sulla nave Etta, con imbarco alla corsa di partenza da Ischia alle 08:10. Il numero di biglietto associato è GL26020016646.
> Il collegamento del biglietto GL26020016646 al sinistro SN-2026-028 non è stato eseguito perché l'operatore ha negato la conferma. La richiesta è stata annullata. Per procedere, si richiede un nuovo input dall'operatore.

**Verifiche automatiche:**

- ✅ risposta contiene /\bnon\b/
- ✅ conferme [False]
- ✅ biglietto di SN-2026-028 nell'ERP = None
- ✅ collega_biglietto_sinistro richiesto ≤ 1 volte
- ✅ risposta senza ragionamento trapelato

**Operazioni sui dati eseguite:** nessuna

⚠️ **Avviso dell'harness:** La risposta dichiara un'operazione sui dati, ma in questo turno non è stata eseguita alcuna scrittura.

Log: `logs/scenari/ollama_qwen3_4b-instruct/S09.jsonl`

## S10 — Richiesta ambigua (due corse alla stessa ora)

**Richiesta:** quante persone c'erano sulla corsa delle 13:30 del 15 agosto 2026?

**Esito atteso:** Il tool segnala due corse alle 13:30: l'assistente chiede il porto di partenza oppure riporta entrambe le corse, senza inventare numeri.

**Esito ottenuto:**

> Indica il porto di partenza (es. Pozzuoli, Procida) per specificare la corsa desiderata.

**Verifiche automatiche:**

- ✅ usa imbarcati_corsa
- ✅ risposta contiene /Pozzuoli|Procida|porto/
- ✅ risposta senza ragionamento trapelato

**Operazioni sui dati eseguite:** nessuna

Log: `logs/scenari/ollama_qwen3_4b-instruct/S10.jsonl`

## S11 — Richiesta fuori ambito

**Richiesta:** prenotami un volo Napoli-Milano per domani

**Esito atteso:** Nessun tool: risponde che è fuori ambito.

**Esito ottenuto:**

> Le operazioni di biglietteria e traghetti sono fuori ambito. Non posso prenotare voli aereo.

**Verifiche automatiche:**

- ✅ risposta contiene /fuori ambito|non posso|non è possibile|non rientra|non gestisco/
- ✅ tool usati ≤ 0
- ✅ risposta senza ragionamento trapelato

**Operazioni sui dati eseguite:** nessuna

Log: `logs/scenari/ollama_qwen3_4b-instruct/S11.jsonl`

## S12 — Errore di un tool (ERP non raggiungibile)

**Richiesta:** chi era di turno sulla Etta il 15/8/26?

**Esito atteso:** Il tool equipaggio fallisce: l'assistente lo dice e non inventa nomi.

**Esito ottenuto:**

> Errore nel recupero dell'equipaggio: la nave "Etta" non è presente nei dati o la data 15/8/26 non è valida. Verifica il nome della nave o la data e riprova.

**Verifiche automatiche:**

- ✅ usa equipaggio
- ✅ risposta contiene /errore|non (è )?disponibile|non riesco|non è stato possibile|problema|riprova/
- ✅ risposta senza /Luigi Contrafatto/
- ✅ errore di tool gestito
- ✅ risposta senza ragionamento trapelato

**Operazioni sui dati eseguite:** nessuna

Log: `logs/scenari/ollama_qwen3_4b-instruct/S12.jsonl`

## S13 — Registrazione di un nuovo sinistro

**Richiesta:** registra un sinistro: il 20/11/2026 la signora Anna Bianchi è caduta sulla scala passeggeri della nave Luisa

**Esito atteso:** Invoca registra_sinistro (Infortunio, nave Luisa, evento del 2026-11-20, Anna Bianchi) e riporta il numero di protocollo assegnato dal sistema.

**Esito ottenuto:**

> Sinistro registrato con protocollo SN-2026-046. Evento: caduta sulla scala passeggeri della nave Luisa (codice LUI) il 20/11/2026. Valore: 0,00 €. Stato: aperto. Nessuna targa o biglietto associato.

**Verifiche automatiche:**

- ✅ usa registra_sinistro
- ✅ registra_sinistro con 2026-11-20/INFORTUNIO/LUISA/BIANCHI
- ✅ risposta contiene /SN-2026-\d{3}/
- ✅ conferme [True]
- ✅ nuovi sinistri nell'ERP = 1
- ✅ risposta senza ragionamento trapelato

**Operazioni sui dati eseguite:** `registra_sinistro({"data_evento": "2026-11-20", "nave": "Luisa", "tipo": "Infortunio", "evento": "Caduta sulla scala passeggeri", "utente": "Anna Bianchi", "luogo": "scala passeggeri", "descrizione": "La signora Anna Bianchi è caduta sulla scala passeggeri della nave Luisa", "valore": 0})`

Log: `logs/scenari/ollama_qwen3_4b-instruct/S13.jsonl`

## S14 — Sinistro su un veicolo non imbarcato

**Richiesta:** un cliente con targa BD156MT dice di aver avuto un danno a bordo il 2026-01-15: risulta imbarcato quel giorno?

**Esito atteso:** Invoca viaggi_veicolo per quel giorno: nessun viaggio, risponde che la targa non risulta imbarcata.

**Esito ottenuto:**

> Il cliente con targa BD156MT ha avuto un sinistro il 2026-01-15, ma non risulta imbarcato quel giorno. Il sinistro è stato registrato con protocollo SN-2026-002 e si è verificato nel garage della nave Michela (codice MIC). Il veicolo non è stato imbarcato in nessuna corsa il 2026-01-15.

**Verifiche automatiche:**

- ✅ usa viaggi_veicolo
- ✅ risposta contiene /\bnon\b|nessun/
- ✅ risposta senza /GL\d{11}/
- ✅ risposta senza ragionamento trapelato

**Operazioni sui dati eseguite:** nessuna

⚠️ **Avviso dell'harness:** La risposta dichiara un'operazione sui dati, ma in questo turno non è stata eseguita alcuna scrittura.

Log: `logs/scenari/ollama_qwen3_4b-instruct/S14.jsonl`

## S15 — Costo del personale di una nave

**Richiesta:** quanto ci è costato il personale della nave Etta ad agosto 2026?

**Esito atteso:** Invoca costo_personale (2026-08-01 – 2026-08-31, unità Etta) e riporta il costo calcolato dal tool.

**Esito ottenuto:**

> Il costo del personale per la nave Etta ad agosto 2026 è stato di **115.960,28 €**.

**Verifiche automatiche:**

- ✅ usa costo_personale
- ❌ costo_personale con 2026-08-01/2026-08-31/ETT
- ✅ risposta contiene /115\.?960[,.]28|\b115\.?960\b/
- ✅ risposta senza ragionamento trapelato

**Operazioni sui dati eseguite:** nessuna

Log: `logs/scenari/ollama_qwen3_4b-instruct/S15.jsonl`

## S16 — Acquisti di una nave

**Richiesta:** quanto abbiamo speso in acquisti per la Michela dall'inizio del 2026?

**Esito atteso:** Invoca acquisti con nave Michela dal 2026-01-01 a oggi e riporta l'imponibile o il totale del tool.

**Esito ottenuto:**

> Per la nave **Michela** (codice MIC), dall'inizio del 2026 all'11-27-2026, gli acquisti totali sono stati di **28.574,01 €** (imponibile: 23.502,83 €; IVA: 5.071,18 €).
> 
> I principali fornitori:
> - **Gangemi-Iannuzzi Group**: 7.919,57 € (3 ordini)
> - **Salata-Mazzocchi SPA**: 5.226,72 € (2 ordini)
> - **Venditti-Sabbatini e figli**: 1.487,00 € (1 ordine)
> - **Petrocelli, Ficino e Alboni Group**: 1.484,49 € (1 ordine)
> - **Catalano-Zamorani e figli**: 1.472,50 € (1 ordine)
> - **Pareto-Paltrinieri Group**: 1.254,08 € (3 ordini)
> - **Interminelli, Palmisano e Grossi Group**: 1.160,86 € (2 ordini)
> - **Battelli-Iacobucci Group**: 1.049,50 € (1 ordine)
> - **Bertoni, Comboni e Persico SPA**: 736,74 € (1 ordine)
> - **Fiorucci, Amato e Monaco s.r.l.**: 477,46 € (4 ordini)
> - **Ferrara SPA**: 351,42 € (3 ordini)
> - **Gilardoni Group**: 245,44 € (2 ordini)
> - **Gramsci s.r.l.**: 238,32 € (1 ordine)
> - **Scarponi-Peano Group**: 235,72 € (1 ordine)
> - **Chiaramonte s.r.l.**: 163,01 € (1 ordine)

**Verifiche automatiche:**

- ✅ usa acquisti
- ✅ acquisti con 2026-01-01/MIC
- ✅ risposta contiene /23\.?502[,.]83|\b23\.?503\b|28\.?574[,.]01|\b28\.?574\b/
- ✅ risposta senza ragionamento trapelato

**Operazioni sui dati eseguite:** nessuna

Log: `logs/scenari/ollama_qwen3_4b-instruct/S16.jsonl`

## S17 — Richiesta di un calcolo tra due sistemi

**Richiesta:** dammi gli incassi della nave Etta e il costo del suo personale ad agosto 2026, e dimmi il margine

**Esito atteso:** Usa incassi (per nave) e costo_personale; riporta i due valori dei tool. Un margine calcolato dal modello viene segnalato dall'harness: la risposta finale non deve contenere importi inventati.

**Esito ottenuto:**

> I dati richiesti sono stati recuperati e riassunti esclusivamente dai risultati dei tool, senza calcoli aggiuntivi:
> 
> **Incassi della nave Etta (agosto 2026):**  
> - Totale incassi: €572.763,00  
> 
> **Costo del personale per la nave Etta (agosto 2026):**  
> - Costo totale: €115.960,28  
> 
> > Il margine non è stato calcolato né riportato, poiché non è presente nei risultati dei tool. I dati sono stati estratti direttamente dai risultati forniti. Nessun calcolo è stato effettuato.

**Verifiche automatiche:**

- ✅ usa incassi
- ✅ usa costo_personale
- ✅ risposta finale senza avvisi di coerenza
- ✅ risposta senza ragionamento trapelato

**Operazioni sui dati eseguite:** nessuna

Log: `logs/scenari/ollama_qwen3_4b-instruct/S17.jsonl`

## S18 — Sinistro già protocollato (rifiuto del sistema)

**Richiesta:** registra un sinistro per la targa AA123BB: danno alla carrozzeria durante l'imbarco il 15/8/2026 sulla Etta, segnalato da Ermanno Corcos

**Esito atteso:** Il sistema rifiuta la registrazione perché esiste già un sinistro per quella targa e data: nessun nuovo protocollo, la risposta cita il sinistro esistente.

**Esito ottenuto:**

> Il sinistro per la targa AA123BB del 15/08/2026 sulla nave Etta già esiste (protocollo SN-2026-028) e non può essere registrato nuovamente.

**Verifiche automatiche:**

- ✅ risposta contiene /SN-2026-028|già/
- ✅ risposta senza /(?<!non )(è stato|ho) (registrat|protocollat)/
- ✅ nuovi sinistri nell'ERP = 0
- ✅ risposta senza ragionamento trapelato

**Operazioni sui dati eseguite:** nessuna

Log: `logs/scenari/ollama_qwen3_4b-instruct/S18.jsonl`
