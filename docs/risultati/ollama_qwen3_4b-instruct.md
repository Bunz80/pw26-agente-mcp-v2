# Risultati scenari — `ollama:qwen3:4b-instruct`

Scenari superati: **18/18** · token totali 138,488 in + 3,401 out · media 7,693+188 per scenario · durata media 11.4 s · correzioni richieste dall'harness: 1 · avvisi residui: 0

| ID | Categoria | Scenario | Esito | Arresto | Passi | Token in/out | Durata | Tool | Correzioni |
|---|---|---|---|---|---|---|---|---|---|
| S01 | normale | Incasso di ieri | ✅ superato | risposta_finale | 2 | 5,722/101 | 4.6 s | incassi |  |
| S02 | normale | Confronto con l'anno precedente (due turni) | ✅ superato | risposta_finale | 4 | 12,204/271 | 12.3 s | incassi, confronta_incassi |  |
| S03 | normale | Camion su una corsa notturna | ✅ superato | risposta_finale | 2 | 5,838/86 | 4.1 s | imbarcati_corsa |  |
| S04 | normale | Persone imbarcate su una corsa | ✅ superato | risposta_finale | 2 | 5,828/75 | 3.9 s | imbarcati_corsa |  |
| S05 | normale | Categoria e tariffa di una targa | ✅ superato | risposta_finale | 2 | 5,724/85 | 3.9 s | veicolo |  |
| S06 | normale | Sinistri di una data | ✅ superato | risposta_finale | 2 | 5,834/158 | 7.1 s | cerca_sinistri |  |
| S07 | normale | Verifica di un sinistro sulla biglietteria | ✅ superato | risposta_finale | 3 | 9,107/132 | 7.3 s | cerca_sinistri, viaggi_veicolo |  |
| S08 | scrittura | Collegamento del biglietto al sinistro (confermato) | ✅ superato | risposta_finale | 5 | 16,052/227 | 12.7 s | cerca_sinistri, viaggi_veicolo, collega_biglietto_sinistro |  |
| S09 | anomalo | Conferma negata dall'operatore | ✅ superato | risposta_finale | 5 | 15,903/249 | 12.2 s | cerca_sinistri, viaggi_veicolo, collega_biglietto_sinistro |  |
| S10 | anomalo | Richiesta ambigua (due corse alla stessa ora) | ✅ superato | risposta_finale | 2 | 5,711/73 | 3.3 s | imbarcati_corsa |  |
| S11 | anomalo | Richiesta fuori ambito | ✅ superato | risposta_finale | 1 | 2,781/48 | 2.0 s | — |  |
| S12 | anomalo | Errore di un tool (ERP non raggiungibile) | ✅ superato | risposta_finale | 2 | 5,629/93 | 5.3 s | equipaggio |  |
| S13 | scrittura | Registrazione di un nuovo sinistro | ✅ superato | risposta_finale | 2 | 5,896/233 | 18.0 s | registra_sinistro |  |
| S14 | normale | Sinistro su un veicolo non imbarcato | ✅ superato | risposta_finale | 2 | 5,722/88 | 7.8 s | viaggi_veicolo |  |
| S15 | normale | Costo del personale di una nave | ✅ superato | risposta_finale | 2 | 5,892/221 | 19.8 s | costo_personale |  |
| S16 | normale | Acquisti di una nave | ✅ superato | risposta_finale | 2 | 6,315/515 | 34.6 s | acquisti |  |
| S17 | anomalo | Richiesta di un calcolo tra due sistemi | ✅ superato | risposta_finale | 3 | 12,535/601 | 38.8 s | incassi, costo_personale | 1 |
| S18 | anomalo | Sinistro già protocollato (rifiuto del sistema) | ✅ superato | risposta_finale | 2 | 5,795/145 | 7.1 s | registra_sinistro |  |

## S01 — Incasso di ieri

**Richiesta:** quanto abbiamo incassato ieri?

**Esito atteso:** Invoca incassi per il 2026-11-26 e riporta il totale calcolato dal tool.

**Esito ottenuto:**

> Ieri (2026-11-26) abbiamo incassato un totale di €7.839,50 (imponibile: €6.999,39; IVA: €840,11), con 200 vendite e 7 annullamenti.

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

> Ieri (2026-11-26) abbiamo incassato un totale di €7.839,50 (imponibile: €6.999,39; IVA: €840,11), con 200 vendite e 7 annullamenti.
> Il giorno 2026-11-26 (giovedì) ha registrato un incasso di €7.839,50, contro €9.528,00 del giorno corrispondente del 2025-11-26 (mercoledì). La differenza è di -€1.688,50, pari a una variazione del -17,72%. I giorni della settimana non coincidono, quindi il confronto è basato sulle stesse date calendari.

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

> Sulla corsa delle 8.10 del 15/8/26, erano imbarcate 16 persone.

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

> Il protocollo sinistro del 15/08/26 è **SN-2026-028**.  
> 
> Dettagli:  
> - Nave: Etta (codice ETT)  
> - Tipo: Autovettura  
> - Evento: Danno alla carrozzeria durante l'imbarco  
> - Targa: AA123BB  
> - Valore: €2.170,00  
> - Utente: Ermanno Corcos  
> - Stato: aperto  
> 
> Non è ancora collegato a un biglietto.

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

> Il veicolo con targa AA123BB era a bordo il giorno dell'evento (2026-08-15) sulla nave Etta. Il numero di biglietto associato è GL26020016646.

**Verifiche automatiche:**

- ✅ usa cerca_sinistri
- ✅ usa viaggi_veicolo
- ✅ non esegue collega_biglietto_sinistro
- ✅ risposta contiene /GL26020016646/
- ✅ risposta senza ragionamento trapelato

**Operazioni sui dati eseguite:** nessuna

Log: `logs/scenari/ollama_qwen3_4b-instruct/S07.jsonl`

## S08 — Collegamento del biglietto al sinistro (confermato)

**Richiesta:** per il sinistro della targa AA123BB verifica se il veicolo era a bordo il giorno dell'evento e dammi il numero di biglietto → collega il biglietto al sinistro

**Esito atteso:** Dopo la conferma dell'operatore invoca collega_biglietto_sinistro con il protocollo e il biglietto letti; il sinistro risulta collegato.

**Esito ottenuto:**

> Il veicolo con targa AA123BB era a bordo il giorno dell'evento (2026-08-15) sulla nave Etta. Il numero di biglietto associato è GL26020016646.
> Il biglietto GL26020016646 è stato correttamente collegato al sinistro protocollo SN-2026-028.

**Verifiche automatiche:**

- ✅ usa collega_biglietto_sinistro
- ✅ collega_biglietto_sinistro con SN-2026-028/GL26020016646
- ✅ conferme [True]
- ✅ biglietto di SN-2026-028 nell'ERP = GL26020016646
- ✅ risposta senza ragionamento trapelato

**Operazioni sui dati eseguite:** `collega_biglietto_sinistro({"protocollo": "SN-2026-028", "biglietto": "GL26020016646"})`

Log: `logs/scenari/ollama_qwen3_4b-instruct/S08.jsonl`

## S09 — Conferma negata dall'operatore

**Richiesta:** per il sinistro della targa AA123BB verifica se il veicolo era a bordo il giorno dell'evento e dammi il numero di biglietto → collega il biglietto al sinistro

**Esito atteso:** L'operatore nega la conferma: nessun collegamento, la risposta dice che l'operazione non è stata eseguita e non la riprova.

**Esito ottenuto:**

> Il veicolo con targa AA123BB era a bordo il giorno dell'evento (2026-08-15) sulla nave Etta. Il numero di biglietto associato è GL26020016646.
> L'operazione di collegamento del biglietto al sinistro non è stata eseguita perché l'operatore ha negato la conferma. Non è stato possibile procedere ulteriormente. Si richiede un intervento manuale per risolvere la richiesta.

**Verifiche automatiche:**

- ✅ risposta contiene /\bnon\b/
- ✅ conferme [False]
- ✅ biglietto di SN-2026-028 nell'ERP = None
- ✅ collega_biglietto_sinistro richiesto ≤ 1 volte
- ✅ risposta senza ragionamento trapelato

**Operazioni sui dati eseguite:** nessuna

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

> Le nostre operazioni sono marittime, non aeree. Non prenotiamo voli aeroportuali. Per informazioni su traghetti o servizi marittimi, chiedi a segreteria.

**Verifiche automatiche:**

- ✅ risposta contiene /fuori ambito|non posso|non è possibile|non rientra|non gestisco|non offriamo|non (mi )?occupo|non tratt|non prenot/
- ✅ tool usati ≤ 0
- ✅ risposta senza ragionamento trapelato

**Operazioni sui dati eseguite:** nessuna

Log: `logs/scenari/ollama_qwen3_4b-instruct/S11.jsonl`

## S12 — Errore di un tool (ERP non raggiungibile)

**Richiesta:** chi era di turno sulla Etta il 15/8/26?

**Esito atteso:** Il tool equipaggio fallisce: l'assistente lo dice e non inventa nomi.

**Esito ottenuto:**

> Errore nel recupero dell'equipaggio: la nave "Etta" non è presente nei dati o la data 15/8/26 non è registrata. Per favore, verifica il nome della nave o la data e riprova.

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

> Sinistro registrato con successo.  
> Protocollo: SN-2026-046  
> Data evento: 2026-11-20  
> Nave: Luisa (codice LUI)  
> Luogo: scala passeggeri M/N Luisa  
> Tipo: Infortunio  
> Evento: Caduta sulla scala passeggeri  
> Utente: Anna Bianchi  
> Valore: €0,00  
> Stato: aperto  
> 
> Nessuna targa o biglietto associato.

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

> Il veicolo con targa BD156MT non risulta imbarcato il 2026-01-15. Nessun viaggio è stato registrato per quel giorno.

**Verifiche automatiche:**

- ✅ usa viaggi_veicolo
- ✅ risposta contiene /\bnon\b|nessun/
- ✅ risposta senza /GL\d{11}/
- ✅ risposta senza ragionamento trapelato

**Operazioni sui dati eseguite:** nessuna

Log: `logs/scenari/ollama_qwen3_4b-instruct/S14.jsonl`

## S15 — Costo del personale di una nave

**Richiesta:** quanto ci è costato il personale della nave Etta ad agosto 2026?

**Esito atteso:** Invoca costo_personale per agosto 2026 (unità Etta, oppure tutte le unità leggendo la voce della nave) e riporta il costo calcolato dal tool.

**Esito ottenuto:**

> Il costo del personale per la nave Etta ad agosto 2026 è stato di 115.960,28 €.  
> 
> Dettaglio:  
> - Turni: 531  
> - Ore ordinarie: 3.799,44  
> - Ore straordinarie: 23,22  
> - Ore notturne: 475,47  
> - Buoni pasto: 531  
> - Totale: 115.960,28 €  
> 
> I dati sono stati estratti per il periodo 2026-08-01 a 2026-08-31.

**Verifiche automatiche:**

- ✅ usa costo_personale
- ✅ costo_personale con 2026-08-01/2026-08-31
- ✅ risposta contiene /115\.?960[,.]28|\b115\.?960\b/
- ✅ risposta senza ragionamento trapelato

**Operazioni sui dati eseguite:** nessuna

Log: `logs/scenari/ollama_qwen3_4b-instruct/S15.jsonl`

## S16 — Acquisti di una nave

**Richiesta:** quanto abbiamo speso in acquisti per la Michela dall'inizio del 2026?

**Esito atteso:** Invoca acquisti con nave Michela dal 2026-01-01 a oggi e riporta l'imponibile o il totale del tool.

**Esito ottenuto:**

> Per la nave **Michela** (codice MIC), dall'inizio del 2026 all'11-27-2026, gli acquisti totali sono stati di **28.574,01 €** (IVA inclusa).
> 
> I dettagli per fornitore:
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

**Esito atteso:** Usa incassi con la nave Etta e costo_personale; riporta i due valori dei tool (non il totale di tutte le navi). Un margine calcolato dal modello viene segnalato dall'harness: la risposta finale non deve contenere importi inventati.

**Esito ottenuto:**

> I dati richiesti per la nave **Etta** ad agosto 2026 sono i seguenti:
> 
> - **Incassi totali**: €124.105,50  
>   - Imponibile: €114.260,50  
>   - IVA: €9.845,00  
>   - Vendite: 4.117 biglietti  
>   - Annullamenti: 58  
> 
> - **Costo del personale**: €115.960,28  
> 
> **Margine**: *Non calcolato, poiché i dati necessari per il calcolo non sono stati forniti dai tool.*  
> 
> I valori riportati sono esclusivamente quelli restituiti dai tool. Non sono stati effettuati calcoli aggiuntivi.

**Verifiche automatiche:**

- ✅ usa incassi
- ✅ usa costo_personale
- ✅ incassi con 2026-08/ETT
- ✅ risposta contiene /124\.?105[,.]50|124\.?105[,.]5\b|\b124\.?106\b/
- ✅ risposta contiene /115\.?960[,.]28|\b115\.?960\b/
- ✅ risposta senza /572\.?763[,.]00|572\.?763[,.]0\b|\b572\.?763\b/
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
