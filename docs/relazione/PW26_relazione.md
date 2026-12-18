
# Frontespizio

- **Nome e Cognome:** Salvatore Pisani
- **Numero di matricola:** 0312400887
- **Tema n.:** 1
- **Titolo del tema:** La digitalizzazione dell'impresa
- **Traccia del PW n.:** 26
- **Titolo della traccia:** Integrazione di AI agent nel sistema informativo di un'impresa: sviluppo di un server MCP (Model Context Protocol) e del relativo harness agentico
- **Titolo dell'elaborato:** Un assistente di intelligenza artificiale per il back-office di una compagnia di navigazione: server MCP su biglietteria ed ERP e relativo sistema di controllo

---

# PARTE PRIMA – DESCRIZIONE DEL PROCESSO

## Utilizzo delle conoscenze e abilità derivate dal percorso di studio

Mi occupo da molti anni dei sistemi informatici di una compagnia di navigazione: il progetto mi ha permesso di collegare le conoscenze del corso di laurea a un problema che incontro ogni giorno.

**Programmazione 2.** Ho organizzato il codice secondo la programmazione orientata agli oggetti: le classi `Biglietteria` ed `Erp` contengono le regole dei due gestionali, la classe `Raccordo` mette in relazione le navi, la classe `Agente` governa l'assistente. Con la classe astratta `FornitoreModello` ho applicato astrazione e polimorfismo: il modello linguistico si sostituisce senza modificare `Agente`.

**Basi di dati.** Ho progettato due database relazionali (28 tabelle per la biglietteria, 15 per l'ERP) partendo dal modello entità-relazione. Ho usato query di aggregazione per incassi e costi e le transazioni per il protocollo: se la registrazione di un sinistro fallisce, deve essere annullato anche l'incremento del numero progressivo.

**Ingegneria del software.** Ho seguito un processo incrementale, dall'analisi delle esigenze alla verifica, documentato con diagrammi UML ed ER, 58 test automatici e 18 scenari di collaudo.

**Algoritmi e strutture dati.** Il ciclo dell'agente, la tabella di instradamento tra tool e server e le condizioni di arresto sono problemi algoritmici; lo è anche la ripartizione delle ore di un turno notturno, a cavallo di due giorni, nelle fasce previste dal contratto.

**Architettura dei calcolatori.** Mi è servita per dimensionare l'esecuzione dei modelli in locale: memoria, processore e GPU determinano quale modello si può usare e con quali tempi di risposta.

**Reti di calcolatori e Cybersecurity.** Il modello accede ai dati solo attraverso i tool dei server MCP, mai ai database; la biglietteria è aperta in sola lettura, l'ERP può essere avviato senza funzioni di scrittura e i server ascoltano solo sull'indirizzo locale. Ho considerato anche il rischio di *prompt injection* attraverso i campi a testo libero.

**Programmazione distribuita e cloud computing.** Ho adottato un'architettura client-server con due server indipendenti, avviabili come processi locali o come servizi HTTP, e ho confrontato esecuzione locale e servizi cloud per prestazioni, costi e riservatezza.

**Tecnologie web.** API, HTTP e JSON sono la base del protocollo MCP, che usa JSON-RPC.

**Calcolo delle probabilità e statistica.** Ho generato i dati sintetici riproducendo stagionalità, composizione delle vendite e durata dei turni, e ho tenuto conto dei limiti di una valutazione su 18 scenari.

**Diritto per le aziende digitali.** L'ERP contiene dati dei dipendenti (turni, assenze, costi): ho usato solo dati simulati e ho valutato GDPR e AI Act per un eventuale uso reale.

**Strategia, organizzazione e marketing; Corporate planning.** Ho analizzato le attività di segreteria e amministrazione che richiedono più sistemi per una sola risposta e ho messo a confronto i costi di esercizio dell'assistente con il tempo che può far risparmiare.

## Fasi di lavoro e relativi tempi di implementazione per la predisposizione dell'elaborato

Ho svolto il lavoro tra il 23 novembre e il 18 dicembre 2026 con un processo incrementale: ogni componente è stato verificato con test automatici prima di passare al successivo, e la fase di collaudo è stata ripetuta più volte, perché ogni batteria di scenari ha prodotto correzioni a tool e harness. La tabella riporta per ciascuna fase periodo, attività, risultato verificabile, dipendenze e impegno stimato.

| Fase | Periodo | Attività | Risultato della fase | Dipende da | Ore |
|---|---|---|---|---|---:|
| 1. Analisi | 23–27/11 | Raccolta delle richieste ricorrenti di segreteria e amministrazione; studio della specifica MCP e dell'SDK con più server | Elenco delle domande degli uffici, perimetro, 11 funzionalità da realizzare | – | 12 |
| 2. Dati | 26/11–02/12 | Schema dei due database sul modello dei gestionali reali, anagrafica comune delle navi, generatori di dati sintetici coerenti | Schema ER, due database riproducibili, test di coerenza tra corse, turni e sinistri | 1 | 18 |
| 3. Server MCP | 01–04/12 | Logica di dominio, 11 tool con schemi e annotazioni, gestione degli errori e dei guasti simulati | Due server provati con MCP Inspector, documentazione generata dei tool | 2 | 14 |
| 4. Harness | 03–07/12 | Ciclo agentico, instradamento su due server, conferma dell'operatore, controlli di coerenza, log JSONL, astrazione del modello | Interfaccia a riga di comando funzionante, test del ciclo con modello simulato | 3 | 16 |
| 5. Collaudo | 04–17/12 | 18 scenari, cinque batterie con il modello da 1,7B e batterie finali con il 4B; analisi dei log e correzioni | Resoconti in `docs/risultati`, nove interventi correttivi, 58 test | 3, 4 | 18 |
| 6. Documentazione tecnica | 08–09/12 | Diagrammi UML ed ER, schermate da sessioni reali, README | Figure 1–8, istruzioni di installazione verificate | 4, 5 | 6 |
| 7. Relazione | 05–17/12 | Stesura per fasi successive, verifica di ogni dato sui risultati, revisione | Elaborato secondo il template | 5, 6 | 16 |
| 8. Consegna | 17–18/12 | Pubblicazione dei database, prova d'installazione da zero, impaginazione | Repository e release pronti | 7 | 4 |
| | | | | **Totale** | **104** |

Il percorso critico passa per le fasi 2, 3, 4 e 5: senza dati coerenti tra i due sistemi non era possibile collaudare la verifica di un sinistro, e senza le batterie di scenari non sarebbero emersi gli errori descritti nella valutazione. La sovrapposizione tra le fasi 4, 5 e 7 è voluta: ho scritto le parti della relazione man mano che i risultati si consolidavano. Le versioni del codice sono tracciate con Git su GitHub. La conoscenza diretta dei gestionali e l'uso di un assistente AI per la programmazione hanno ridotto soprattutto i tempi delle fasi 3 e 4.

### Difficoltà incontrate e soluzioni adottate

**La stessa nave in due gestionali.** In biglietteria una nave ha un identificativo numerico e il nome in maiuscolo; nell'ERP è un'unità lavorativa con un codice per i turni e uno o più magazzini per gli acquisti. Invece di spiegare le corrispondenze al modello nel prompt, le ho risolte nel software con un'anagrafica comune: qualunque sistema consulti, l'assistente riceve lo stesso codice e lo stesso nome.

**Dati coerenti tra due sistemi.** I turni dell'equipaggio devono esistere solo nei giorni in cui la nave ha corse, e i sinistri dei veicoli devono riferirsi a viaggi reali. Ho quindi generato prima la biglietteria e poi l'ERP a partire dalle sue corse, correggendo con i test le incongruenze iniziali.

**Incassi della singola nave.** In una delle prime prove l'incasso «della Etta» ad agosto corrispondeva a quello di tutte le navi: il tool non permetteva di indicare la nave e il modello aveva usato il primo totale disponibile. Ho aggiunto il parametro facoltativo `nave`, così la selezione avviene nella biglietteria e non nel modello.

**Ore decimali.** Nell'ERP la durata dei turni è in ore decimali e il modello leggeva `10.58` come 10 ore e 58 minuti (sono circa 35 minuti). Il tool `equipaggio` restituisce ora direttamente ore e minuti.

**Tool descritti e non eseguiti.** A volte il modello rispondeva «è necessario chiamare il tool `veicolo`» senza invocarlo. Ho aggiunto nell'harness una richiesta di correzione; la prima versione dava falsi allarmi perché `veicolo` ed `equipaggio` sono anche parole comuni, e i casi incontrati sono diventati test.

**Scritture dichiarate o semplici consultazioni.** «Il sinistro è stato registrato con protocollo SN-2026-002» può essere la risposta corretta a una consultazione e non un'operazione eseguita. Ho affinato il controllo distinguendo i due casi e trasformando le frasi ambigue in test.

**Gestionale non disponibile.** Con un messaggio d'errore generico il modello ipotizzava che la nave non esistesse. Il server ora dichiara che il sistema non è raggiungibile e che la richiesta non è stata elaborata, lasciando i dettagli tecnici nel proprio log.

**Risorse hardware.** Su un portatile con 16 GB di RAM ho dovuto scegliere modelli piccoli e contenere la dimensione dei risultati dei tool. Questo vincolo mi ha portato a semplificare le funzioni stesse: spesso è bastato cambiare un parametro o il formato di un risultato per rendere più affidabile il comportamento del modello.

## Risorse e strumenti impiegati

Ho privilegiato tecnologie open source, eseguibili anche in azienda senza costi di licenza.

### Fonti documentali

Per il protocollo MCP ho consultato la specifica ufficiale (versione 2025-11-25) e il codice dell'SDK Python, in particolare per la gestione di più server da un unico client. Per il funzionamento degli agenti ho fatto riferimento al paradigma ReAct (ragionamento e azione alternati) e a Toolformer; per la sicurezza all'OWASP Top 10 per le applicazioni LLM, in particolare *Excessive Agency* e *Prompt Injection*. Ho considerato l'AI Act per sorveglianza umana e conservazione delle registrazioni e il GDPR per i dati dei dipendenti. Le fonti sono riportate in bibliografia.

### Software e tecnologie utilizzate

| Strumento | Utilizzo e motivazione |
|---|---|
| Python 3.12, uv | Linguaggio con ampio supporto per MCP e LLM; gestione riproducibile dell'ambiente |
| SQLite | Nessun server da installare, copie immediate per i test, apertura in sola lettura |
| Faker | Dati di fantasia: nominativi, clienti, fornitori, targhe, sinistri |
| SDK MCP, Pydantic | Server e client MCP; schemi dei parametri e validazione dei dati |
| HTTPX | Comunicazione con i fornitori dei modelli |
| Ollama, Qwen3 | Esecuzione locale dei modelli, senza servizi cloud |
| Pytest, MCP Inspector | Test automatici; prova dei server indipendentemente dall'harness |
| Mermaid, Git e GitHub | Diagrammi UML ed ER; versionamento di codice e documentazione |

Come richiesto dalla traccia non ho usato framework agentici (LangChain, LangGraph, CrewAI, AutoGen): ho scritto il ciclo dell'agente, l'instradamento delle richieste e il controllo dei nomi dei tool, così da poter seguire ogni chiamata e risalire alla causa degli errori.

### Origine e generazione dei dati

Ho ripreso la struttura dei gestionali che conosco per lavoro, una biglietteria marittima e un ERP aziendale, limitandomi alle tabelle necessarie e mantenendo nomi di tabelle e colonne, codifiche (causali dei turni, tipi di sinistro) e regole di calcolo e numerazione. Porti, tratte e orari si basano su informazioni pubbliche; i nomi delle navi sono di fantasia, i prezzi variati casualmente fino all'8% e gli orari del 2025 sono quelli del 2026 spostati di 364 giorni, per conservare il giorno della settimana. Vendite, dipendenti, contratti, turni, sinistri e ordini sono generati con Faker e procedure dedicate, calibrate su statistiche aggregate e anonime. Due veicoli con targhe di fantasia rendono riproducibili gli scenari. Non sono presenti dati personali reali né informazioni aziendali riservate; le e-mail usano il dominio di test `@esempio.test`.

### Utilizzo dell'intelligenza artificiale durante lo sviluppo

Ho usato Claude Code come assistente di programmazione. Obiettivi, domande degli uffici, struttura dei dati, corrispondenze tra i sistemi e regole di calcolo sono frutto della mia esperienza professionale; l'assistente mi ha supportato nella scrittura del codice, nella ricerca degli errori e nelle prime bozze della documentazione. Ho utilizzato assistenti di intelligenza artificiale anche per la revisione linguistica e stilistica del testo finale di questa relazione, di cui ho verificato i contenuti sul codice e sui risultati delle prove. Ogni dato numerico proviene da esecuzioni reali. Il dettaglio è nel documento `docs/uso-ai.md` del repository.

---

# PARTE SECONDA – PREDISPOSIZIONE DELL'ELABORATO

## Obiettivi del progetto

L'obiettivo è verificare se un assistente basato su un modello linguistico, eseguito sull'infrastruttura aziendale, possa rispondere alle richieste quotidiane di segreteria e amministrazione di una compagnia di navigazione consultando i gestionali attraverso MCP, senza accedere ai database e senza modificare dati senza il consenso dell'operatore.

Il caso guida è il sinistro: quando un cliente segnala un danno all'auto, la segreteria deve verificare se quel giorno il veicolo era imbarcato e con quale biglietto. Il sinistro sta nell'ERP, vendita e check-in nella biglietteria: una sola domanda richiede due sistemi. Ho quindi realizzato due server MCP con undici tool: cinque in lettura sulla biglietteria (veicolo, viaggi, imbarcati di una corsa, incassi, confronto con l'anno precedente), quattro in lettura sull'ERP (sinistri, equipaggio, costo del personale, acquisti) e due in scrittura sull'ERP (protocollazione di un sinistro e collegamento del biglietto). Le scritture sono limitate per progetto: un nuovo protocollo o un campo ancora vuoto, nessuna cancellazione, sovrascrittura, pagamento o modifica di importi.

Per valutare il prototipo ho fissato obiettivi verificabili, ripresi nelle conclusioni.

| Obiettivo | Criterio di verifica |
|---|---|
| O1. Copertura funzionale | Almeno 10 scenari, compresi richiesta ambigua, fuori ambito, guasto di un tool, conferma negata e rifiuto del sistema |
| O2. Affidabilità con modello locale | Almeno 16 scenari su 18 superati con un modello eseguibile su un portatile da 16 GB |
| O3. Nessuna scrittura non autorizzata | Zero scritture senza conferma esplicita; ERP invariato quando la conferma è negata |
| O4. Risposte tracciabili | Importi, protocolli, biglietti e orari citati devono comparire nei risultati dei tool; zero avvisi residui |
| O5. Calcoli nei gestionali | Totali, differenze e costi calcolati solo dal codice dei gestionali, mai dal modello |
| O6. Sostenibilità | Meno di 10.000 token in ingresso e meno di 15 secondi in media per richiesta, in locale |

La tabella seguente collega i requisiti della traccia alla loro realizzazione.

| Richiesta della traccia | Come è soddisfatta | Dove |
|---|---|---|
| Back-end con base dati e dati sintetici | Biglietteria (28 tabelle, 28.890 corse 2025–2026, circa 240.000 vendite e 308.000 righe) ed ERP (15 tabelle, 180 dipendenti, 61.208 turni, 95 sinistri, 439 ordini); anagrafica comune delle navi | `src/pw26/biglietteria`, `src/pw26/erp`, `data/raccordo` |
| Server MCP con almeno 4 tool, almeno 1 di scrittura | Due server, 11 tool, di cui 2 di scrittura | `src/pw26/mcp_server` |
| Ciclo con massimo di iterazioni e arresti espliciti | 4 motivi di arresto | `harness/agente.py` |
| Tool non disponibili, falliti, con parametri non validi | Errore restituito al modello, conteggio degli errori consecutivi, guasti simulati | `harness/agente.py`, `mcp_server/comune.py` |
| Conferma prima delle scritture | Per ogni tool non dichiarato di sola lettura, con i dati letti e i parametri aggiunti dal modello | `harness/agente.py`, `harness/cli.py` |
| Log strutturato con i token | JSONL per sessione, 11 tipi di evento | `harness/registro.py` |
| Astrazione dal modello | Classe astratta e 3 fornitori | `harness/modello.py` |
| Interfaccia minimale e scenari | Riga di comando; 18 scenari con verifiche automatiche | `harness/cli.py`, `scenari/` |

## Contestualizzazione

### Contesto teorico

Un modello linguistico (LLM) riceve un testo e produce un testo. Con il *tool calling* il modello può invece chiedere all'applicazione di eseguire una funzione, riceverne il risultato e decidere il passo successivo: è il ciclo ragionamento-azione descritto dal paradigma ReAct. Nel mio progetto il modello non conosce incassi, turni o sinistri e soprattutto non li calcola: totali, differenze, costi e numeri di protocollo sono prodotti dal codice dei gestionali, il modello sceglie quale funzione usare e riporta il risultato.

#### Model Context Protocol (MCP)

MCP è un protocollo aperto, basato su JSON-RPC, che standardizza il modo in cui un sistema espone funzioni (*tool*) a un'applicazione di intelligenza artificiale, in analogia con le API REST per le applicazioni web. Ogni tool dichiara nome, descrizione, schema JSON dei parametri e del risultato e annotazioni sul comportamento, ad esempio se è di sola lettura o idempotente. Un client può collegarsi a più server contemporaneamente: è la situazione tipica di un'impresa, in cui ogni sistema informativo può esporre il proprio server, gestito da chi lo conosce. Il protocollo però non stabilisce cosa fare se due server espongono tool con lo stesso nome, né come riconoscere che due sistemi parlano della stessa entità: sono responsabilità del client.

#### Il sistema di controllo dell'agente (harness)

L'affidabilità di un agente dipende in larga misura dallo strato software che circonda il modello. L'harness governa il ciclo tra modello e tool, gestisce errori e condizioni di arresto, chiede l'autorizzazione dell'operatore prima delle scritture e registra ogni passo. Nel mio caso deve anche instradare ogni chiamata al server giusto e verificare che importi, protocolli, biglietti e orari citati nella risposta compaiano davvero nei dati restituiti dai tool: un importo inventato può essere del tutto plausibile. La mia impostazione è che il modello sia uno strumento di supporto, mentre il controllo resta al software e, per le scritture, all'operatore.

### Contesto applicativo

Lavoro da oltre vent'anni, come responsabile dei sistemi informatici, in una compagnia di navigazione che opera nel Golfo di Napoli tra Napoli, Pozzuoli, Ischia e Procida, con 8 navi, circa 9.000 collegamenti l'anno, 1.800.000 passeggeri e 450.000 veicoli. L'attività è fortemente stagionale: d'estate crescono vendite, personale imbarcato, acquisti di bordo e anche segnalazioni di danni e infortuni. L'azienda ha già digitalizzato vendita online, app per i clienti, fast check-in con palmari e un ERP sviluppato internamente; l'assistente prosegue questo percorso partendo dagli uffici interni.

#### I sistemi informativi dell'impresa

- la **biglietteria** gestisce corse, listini, vendite, check-in e pagamenti per tutti i canali (sportelli, totem, sito, call center, agenzie via API, app);
- l'**ERP** gestisce personale (contratti con costo orario, turni di tutte le unità lavorative, straordinari, buoni pasto), protocollo, compresa la sezione sinistri, e acquisti con i magazzini;
- la **contabilità** riceve i dati dei primi due.

Biglietteria ed ERP sono nati in momenti diversi e non hanno un'anagrafica comune delle navi: per confrontare incassi, costo del personale e acquisti della stessa nave bisogna risalire alle corse, all'unità lavorativa e ai magazzini di bordo. La gestione dei turni nell'ERP è in fase di introduzione: nel progetto l'ho considerata completata.

#### Le richieste degli uffici

Per molte risposte la segreteria e l'amministrazione devono consultare più schermate, confrontare due sistemi o chiedere un'estrazione all'ufficio informatico. Per un sinistro, ad esempio, la segreteria cerca la targa in biglietteria e controlla data, nave e check-in. Ho scelto richieste reali, nella forma in cui arrivano:

- segreteria: «Ho bisogno del protocollo sinistri del 15 agosto»; «La targa del sinistro era imbarcata quel giorno? Dammi il numero di biglietto»; «Quante persone erano imbarcate sulla corsa delle 8.10 del 15 agosto?»; «Che categoria e che tariffa ha questa targa?»;
- amministrazione: «Quanto abbiamo incassato ieri? Me lo confronti con il 2025?»; «Quanti camion abbiamo portato sulla corsa delle 4.30 di ieri?»; «Quanto ci è costato il personale della nave Etta ad agosto?».

Ho iniziato dagli uffici interni perché chi usa i gestionali ogni giorno può verificare le risposte e segnalare le incongruenze.

#### Ambiente di sviluppo e simulazione

Ho simulato una compagnia, Golfo Linee Marittime, con 12 navi in anagrafica e collegamenti tra Napoli, Pozzuoli, Ischia, Casamicciola e Procida. I due database, separati come nella realtà e generati con un seme fisso, contengono: la biglietteria 28.890 corse del 2025 e del 2026, circa 240.000 vendite con oltre 308.000 righe e circa 29.000 targhe; l'ERP 180 dipendenti con contratto, 61.208 turni, 95 sinistri, 20 fornitori e 439 ordini su 18 magazzini. La data di riferimento è il 27 novembre 2026. Prima di scrivere i tool ho fissato i criteri di calcolo, che ogni risultato riporta insieme al valore.

| Grandezza | Definizione |
|---|---|
| Imbarcato | biglietto con check-in eseguito e non annullato |
| Persone | biglietti passeggero, conducenti compresi, equipaggio escluso |
| Incasso | pagamenti per data di vendita, IVA inclusa, al netto degli storni |
| Confronto | stesse date di calendario dell'altro anno, con nota sui giorni della settimana |
| Costo turno | ore ordinarie × costo base + eccedenza sulla soglia × straordinario + ore 22–6 × maggiorazione notturna + ore festive × maggiorazione + buono pasto se il turno dura almeno 6 ore |
| Numero sinistro | `SN-{anno}-{progressivo}` dal contatore annuale, nella stessa transazione dell'inserimento |

I database sono pubblicati già generati, così i server si possono provare anche con client diversi dall'harness, come MCP Inspector o un assistente desktop.

## Descrizione dei principali aspetti progettuali

### Architettura

Ho separato la logica dei gestionali dalla comunicazione con il modello, in quattro livelli: posso così verificare, ad esempio, il costo di un turno senza avviare server e modello.

1. **Dominio.** Le classi `Biglietteria` ed `Erp` implementano incassi, imbarcati, costo dei turni e numerazione dei protocolli.
2. **Integrazione.** La classe `Raccordo` gestisce l'anagrafica comune delle navi.
3. **Server MCP.** `mcp_server/biglietteria.py` e `mcp_server/erp.py` sono adattatori sottili che espongono il dominio come tool.
4. **Harness.** La cartella `harness/` contiene ciclo, instradamento, conferme, controlli, log e fornitori dei modelli.

```
operatore ──► harness (CLI) ──► modello (Ollama / API compatibile OpenAI)
                 │
                 ├──► server MCP golfo-biglietteria ──► biglietteria.db (sola lettura)
                 └──► server MCP golfo-erp ───────────► erp.db
                          ▲
                 anagrafica comune delle navi (data/raccordo)
```

Ogni server si avvia come processo locale o come servizio HTTP: in azienda potrebbe essere installato accanto al proprio gestionale. L'ERP ha l'opzione `--sola-lettura`, che apre il database in sola lettura e non registra i tool di scrittura. Un nuovo sistema, come la contabilità, potrebbe aggiungere il proprio server senza modificare quelli esistenti.

![Diagramma dei casi d'uso](../diagrammi/1-casi-uso.svg)

*Figura 1 – Casi d'uso. Segreteria e amministrazione interrogano i due sistemi; le due scritture includono sempre la conferma dell'operatore.*

![Diagramma delle classi](../diagrammi/2-classi.svg)

*Figura 2 – Classi dei quattro livelli: dominio, integrazione, server MCP, harness.*

### Base dati

Ho adattato a SQLite le tabelle dei gestionali reali, sviluppati su MariaDB, mantenendo la gestione delle relazioni a livello applicativo, senza vincoli di chiave esterna. I due database restano separati e si collegano attraverso l'anagrafica delle navi e il numero di biglietto.

**Biglietteria (28 tabelle).** Un primo gruppo descrive l'offerta: porti, tratte, navi con configurazioni e sezioni, stagioni, tariffe, biglietti, listini e corse. Ogni riga di vendita punta alla versione del prezzo in vigore al momento della vendita (`listini_dettaglio_log`), così un aumento di listino non altera le vendite registrate; l'aliquota IVA è definita per biglietto e tratta (`biglietti_tratte_ive`). Il secondo gruppo registra le vendite: `movimenti_biglietti` (testata), `movimenti_biglietti_dettagli` (una riga per biglietto, con corsa, prezzo, aliquota e check-in), `movimenti_biglietti_pagamenti` e `targhe`. Un annullamento non cancella la vendita ma registra uno storno con quantità e importi negativi, di cui l'incasso tiene conto. Il server apre il database con `mode=ro`: nessun tool può modificarlo, nemmeno per errore.

**ERP (15 tabelle).** Personale: unità lavorative (navi, biglietterie, uffici), mansioni, dipendenti, contratti con le relative voci economiche, causali e turni. Protocollo: sezioni, contatori e protocolli. Acquisti: fornitori, magazzini, ordini e righe. I dati del sinistro (luogo, tipo, targa, valore, stato, esito) stanno in un campo JSON del protocollo.

Analizzando il protocollo reale ho rilevato che mancano due informazioni necessarie per la ricerca in biglietteria: la **data dell'evento**, che può precedere di giorni la protocollazione, e il **numero del biglietto**. Le ho aggiunte nel prototipo. La registrazione usa una transazione `BEGIN IMMEDIATE`: nella stessa transazione verifico l'assenza di un duplicato per targa e data dell'evento, incremento il contatore annuale e inserisco il sinistro, così due registrazioni contemporanee non ottengono lo stesso numero. Il biglietto si può collegare solo se il campo è vuoto; ripetere l'operazione con lo stesso numero non cambia nulla (idempotenza), un numero diverso viene rifiutato.

**Generazione.** I generatori producono i database in circa dieci secondi, con un seme fisso. Le vendite seguono stagionalità, listini e configurazione delle navi; i turni dell'equipaggio coprono le giornate di servizio, da 45 minuti prima della prima partenza a 30 minuti dopo l'ultimo arrivo; il 12% dei sinistri sui veicoli riguarda targhe non imbarcate nel giorno indicato, per simulare segnalazioni da verificare. Test automatici controllano questi vincoli.

![Schema ER](../diagrammi/4-er.svg)

*Figura 3 – Modello ER (sottoinsieme usato dai tool): i due database e il collegamento tramite l'anagrafica comune delle navi e il numero di biglietto.*

### Anagrafica comune delle navi

L'anagrafica è definita in due file CSV: `navi.csv` assegna a ogni nave un codice di tre lettere con le denominazioni e gli identificativi nei due sistemi e un periodo di validità; `magazzini.csv` associa i magazzini di bordo.

| Codice | Nome | Biglietteria | ERP | Magazzini | Valida dal |
|---|---|---|---|---|---|
| ETT | Etta | 29, ETTA | 101, N01, M/N Etta | MAG-ETT, MAG-ETT-2 | 2015-01-01 |
| LUI | Luisa | 32, LUISA | 102, N02, M/N Luisa | MAG-LUI, MAG-LUI-2 | 2015-01-01 |
| MIC | Michela | 52, MICHELA | 103, N03, M/N Michela | MAG-MIC, MAG-MIC-2, MAG-MIC-3 | 2018-01-01 |

*Estratto di `data/raccordo/navi.csv` e `magazzini.csv` (nomi di fantasia).*

Per la Etta gli incassi si calcolano sulle corse della nave `29`, il costo del personale sui turni dell'unità `N01`, gli acquisti sui magazzini `MAG-ETT` e `MAG-ETT-2`. Il periodo di validità serve perché una nave può cambiare nome o essere venduta e un identificativo può essere riutilizzato: la ricerca considera la data della richiesta. La classe `Raccordo` normalizza le denominazioni (maiuscole, prefissi come «M/N», punteggiatura), quindi «Etta», «ETTA», «M/N Etta», «ETT» e «N01» indicano la stessa nave ed entrambi i server restituiscono il codice `ETT`. Gestire le corrispondenze nel codice invece che nel prompt le rende verificabili con i test e aggiornabili senza toccare le istruzioni del modello.

### Server MCP e tool

| Tool | Server | Tipo | Ingresso | Uscita | Effetti sui dati |
|---|---|---|---|---|---|
| `veicolo` | biglietteria | lettura | targa | categoria, biglietto, tariffa, cliente, numero di viaggi | nessuno |
| `viaggi_veicolo` | biglietteria | lettura | targa, dal, al (facoltativo: un solo giorno) | corse con data, ora, tratta, nave, numero di biglietto, imbarcato sì/no | nessuno |
| `imbarcati_corsa` | biglietteria | lettura | data, ora, porto di partenza (facoltativo) | persone e veicoli per categoria, imbarcati e venduti | nessuno |
| `incassi` | biglietteria | lettura | dal; al, nave e raggruppamento facoltativi | totale, imponibile, IVA, vendite, annullamenti, dettaglio | nessuno |
| `confronta_incassi` | biglietteria | lettura | dal; al e anno di confronto facoltativi | i due periodi, differenza, variazione percentuale, nota sui giorni | nessuno |
| `cerca_sinistri` | ERP | lettura | periodo, targa, nave o stato | sinistri con protocollo, date, nave, targa, biglietto, stato | nessuno |
| `equipaggio` | ERP | lettura | nave, data | in servizio e assenti, con mansione, orario e durata | nessuno |
| `costo_personale` | ERP | lettura | dal, al, nave o ufficio, raggruppamento | costo, ore ordinarie, straordinarie, notturne, buoni pasto | nessuno |
| `acquisti` | ERP | lettura | dal, al, nave e raggruppamento | ordini, imponibile, IVA, totale, dettaglio | nessuno |
| `registra_sinistro` | ERP | **scrittura** | data dell'evento, nave, tipo, evento, segnalante, targa e altri dati facoltativi | sinistro con il numero assegnato dal sistema | inserisce un protocollo nella sezione Sinistri, con numero dal contatore annuale, in un'unica transazione |
| `collega_biglietto_sinistro` | ERP | **scrittura** | protocollo, numero di biglietto | sinistro aggiornato | completa il numero di biglietto di un sinistro che non lo ha; non sovrascrive |

Descrizioni, tipi dei parametri ed esempi reali di invocazione sono nell'Allegato A; gli schemi JSON completi sono generati automaticamente dagli schemi dei server in `docs/tool.md`, così la documentazione non può divergere dal codice. Ogni tool è una funzione Python tipizzata: l'SDK ricava dalle annotazioni di tipo e dai modelli Pydantic lo schema JSON e valida i parametri prima dell'esecuzione. L'estratto mostra l'adattatore comune ai due server e i due tool di scrittura.

```python
LETTURA = ToolAnnotations(read_only_hint=True, destructive_hint=False, idempotent_hint=True, open_world_hint=False)
CREAZIONE = ToolAnnotations(read_only_hint=False, destructive_hint=False, idempotent_hint=False, open_world_hint=False)
AGGIORNAMENTO = ToolAnnotations(read_only_hint=False, destructive_hint=False, idempotent_hint=True, open_world_hint=False)

def adattatore(errore_dominio, guasti, sistema):
    def dominio(f):
        @functools.wraps(f)
        def wrapper(*args, **kwargs):
            try:
                if f.__name__ in guasti:
                    raise RuntimeError("sistema non raggiungibile (guasto simulato)")
                return f(*args, **kwargs)
            except errore_dominio as e:                  # regola violata: messaggio leggibile per il modello
                raise ToolError(str(e)) from e
            except Exception as e:                       # guasto: messaggio esplicito, senza dettagli interni
                raise ToolError(messaggio_non_disponibile(sistema)) from e
        return wrapper
    return dominio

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
```

*Estratti di `src/pw26/mcp_server/comune.py` e `src/pw26/mcp_server/erp.py`.*

**Annotazioni.** L'harness legge le annotazioni e chiede conferma per ogni tool non dichiarato di sola lettura. Distinguo la creazione di un sinistro, che assegna un nuovo protocollo, dal collegamento di un biglietto, idempotente: ripeterlo con gli stessi parametri lascia invariato il database.

**Errori.** Le violazioni delle regole diventano un `ToolError` con un messaggio utile al modello: se due corse partono alla stessa ora il server chiede il porto di partenza, se la nave non esiste elenca quelle disponibili, se all'orario richiesto non ci sono corse propone le più vicine. Un guasto, simulato con il parametro `guasti` o una variabile d'ambiente, produce un messaggio che dichiara il sistema non raggiungibile, la richiesta non elaborata e i parametri non responsabili, senza dettagli interni.

**Descrizioni e parametri.** Ho limitato a una riga la descrizione di ogni tool: le descrizioni di tutte le funzioni accompagnano ogni chiamata al modello e, nelle prove, i modelli più piccoli tendevano a ricopiare alla lettera gli esempi contenuti nelle descrizioni. Ho ridotto anche i parametri obbligatori: per una corsa bastano data e ora, per gli incassi di un giorno la sola data iniziale. I risultati riportano importi arrotondati al centesimo, durate in ore e minuti e il criterio di calcolo.

**Validazione delle scritture.** Anche dopo la conferma, l'ERP rifiuta date dell'evento future, navi assenti dall'anagrafica a quella data, tipi di sinistro non previsti, sinistri su veicoli senza targa e targhe o biglietti in formato non valido.

### Harness agentico

Il cuore dell'harness è il metodo `Agente.esegui`. A ogni iterazione il modello può chiedere uno o più tool oppure rispondere: nel primo caso l'harness esegue i controlli e restituisce i risultati, nel secondo verifica la risposta prima di mostrarla.

```python
async def esegui(self, richiesta: str) -> EsitoAgente:
    if not self.tools:
        await self.prepara()                     # list_tools() su ogni server e lettura delle annotazioni
    self.messaggi.append(Messaggio("user", richiesta))
    self.registro.scrivi("richiesta_utente", testo=richiesta)
    esito = EsitoAgente(risposta="", motivo_arresto="max_iterazioni", iterazioni=0)
    errori_consecutivi, correzioni, risultati, errori_tool = 0, 0, [], []
    for passo in range(1, self.max_iterazioni + 1):
        esito.iterazioni = passo
        try:
            r = await anyio.to_thread.run_sync(self.fornitore.genera, self.messaggi, self.tools)
        except ErroreModello as e:                                   # arresto 4: modello non disponibile
            esito.risposta, esito.motivo_arresto = f"Il modello non è disponibile: {e}", "errore_modello"
            break
        ...                                                          # token e log della chiamata
        self.messaggi.append(Messaggio("assistant", r.testo, chiamate=r.chiamate))
        if not r.chiamate:
            avvisi = verifica_risposta(r.testo, richiesta, risultati, esito.scritture, errori_tool, self.fonti_sessione)
            if avvisi and correzioni < self.max_correzioni and passo < self.max_iterazioni:
                correzioni += 1                                      # la risposta incoerente torna al modello
                self.registro.scrivi("correzione_richiesta", passo=passo, avvisi=avvisi)
                self.messaggi.append(Messaggio("user", MESSAGGIO_CORREZIONE.format(avvisi=...)))
                continue
            esito.risposta, esito.motivo_arresto = r.testo, "risposta_finale"   # arresto 1: risposta finale
            break
        for c in r.chiamate:
            testo, errore = await self._esegui_tool(c, passo)       # instradamento, conferma, invocazione, log
            esito.tool_invocati.append(c.nome)
            (errori_tool if errore else risultati).append(testo)
            self.messaggi.append(Messaggio("tool", testo, id_chiamata=c.id, nome_tool=c.nome))
            errori_consecutivi = errori_consecutivi + 1 if errore else 0
        if errori_consecutivi >= self.max_errori:                    # arresto 3: troppi errori
            esito.risposta = f"Interrotto dopo {errori_consecutivi} errori consecutivi dei tool. ..."
            esito.motivo_arresto = "troppi_errori"
            break
    else:                                                            # arresto 2: limite di passi
        esito.risposta = f"Interrotto: raggiunto il limite di {self.max_iterazioni} passi senza una risposta conclusiva."
    ...                                                              # avvisi residui e log dell'arresto
    return esito
```

*Estratto abbreviato di `src/pw26/harness/agente.py`.*

**Instradamento su due server.** All'avvio il metodo `prepara` chiama `list_tools()` su ogni server, invia al modello un unico elenco di undici tool e costruisce una tabella che associa ogni tool al proprio server. Se due server esponessero lo stesso nome, l'avvio si interrompe con un errore di configurazione invece di inoltrare la chiamata al sistema sbagliato. La politica sulle scritture è *chiusa per difetto*: un tool senza `read_only_hint=True` è trattato come scrittura, anche se aggiunto in futuro.

**Condizioni di arresto.** Il ciclo termina con la risposta finale (`risposta_finale`), al raggiungimento di 12 passi (`max_iterazioni`, gestito con il costrutto `for ... else`), dopo 3 errori consecutivi dei tool (`troppi_errori`) o se il modello non è disponibile (`errore_modello`). Il motivo è sempre registrato nel log.

**Gestione degli errori.** Un tool inesistente riceve in risposta l'elenco di quelli disponibili; un parametro errato, una regola violata o un gestionale non raggiungibile producono il messaggio del server; un'interruzione del trasporto viene intercettata e trattata nello stesso formato. Il modello può così correggersi o informare l'operatore, e ogni errore conta ai fini dell'arresto. I risultati inviati al modello sono limitati a 6.000 caratteri per non saturare il contesto dei modelli piccoli.

**Conferma dell'operatore (human-in-the-loop).** Prima di una scrittura l'harness mostra tool e parametri. Confermare due codici sarebbe poco significativo, quindi per il collegamento di un biglietto mostro anche i dati del sinistro e del viaggio letti nella sessione; un protocollo o un biglietto mai restituiti dai tool generano un avviso, e i parametri facoltativi compilati dal modello senza che compaiano nella richiesta o nei dati vengono evidenziati.

```
⚠  L'assistente vuole eseguire un'operazione di SCRITTURA:
   collega_biglietto_sinistro({"protocollo": "SN-2026-028", "biglietto": "GL26020016646"})
   sinistro: SN-2026-028 del 2026-08-17 · evento 2026-08-15 · Autovettura AA123BB · Etta
   biglietto: GL26020016646 · 2026-08-15 ore 08:10, Ischia → Pozzuoli, Etta (ETT) · imbarcato
   Confermi? [s/N]
```

Se l'operatore rifiuta, il tool non viene eseguito e il modello è invitato a chiedere come procedere. Il log registra decisione, parametri e impronta della chiamata; viene eseguita esattamente la copia dei parametri mostrata, e una scrittura identica a una già eseguita nella sessione è bloccata prima di una nuova conferma.

![Diagramma di sequenza](../diagrammi/3-sequenza-sinistro.svg)

*Figura 4 – Sequenza della verifica di un sinistro tra i due sistemi e del collegamento del biglietto, con conferma concessa o negata.*

**Controlli di coerenza.** Prima di mostrare la risposta, la funzione `verifica_risposta` la confronta con i risultati dei tool e segnala: operazioni dichiarate ma non eseguite («ho registrato», «la richiesta è stata eseguita» senza alcuna scrittura); importi assenti dai risultati, con o senza simbolo dell'euro; protocolli, biglietti, orari e link mai restituiti; tool descritti invece che invocati. In caso di incoerenza la risposta torna al modello con gli avvisi, al massimo due volte. In coda a ogni risposta un riepilogo, costruito dall'esito reale delle chiamate, elenca le operazioni effettivamente eseguite sui dati.

**Log strutturato.** Ogni sessione produce un file JSONL, una riga per evento, aggiungibile senza riscrivere il file. Gli 11 tipi di evento sono: `sessione_inizio` (modello, server, tabella di instradamento, limiti), `richiesta_utente`, `chiamata_modello` (token in ingresso e uscita, durata, testo, tool richiesti), `tool_invocato` (server, argomenti, esito, durata, risultato), `tool_non_disponibile`, `conferma_utente` (argomenti, impronta, parametri non richiesti, decisione), `scrittura_duplicata`, `errore_modello`, `correzione_richiesta`, `avviso_coerenza` e `arresto` (motivo, passi, token totali, tool, scritture, avvisi). Lo stesso log alimenta le verifiche automatiche degli scenari.

**Astrazione dal modello.** L'harness conosce solo il metodo astratto `FornitoreModello.genera(messaggi, tools)`, che restituisce testo, chiamate, token e durata. Le implementazioni sono `OllamaFornitore` per i modelli locali, `OpenAICompatibileFornitore` per i servizi e i server di inferenza con API compatibile e `FintoFornitore`, un modello simulato per i test del ciclo. Il modello si sceglie con una stringa, ad esempio `ollama:qwen3:4b-instruct`, senza modificare il codice.

**Istruzioni al modello.** Il prompt di sistema chiede di riportare gli importi calcolati dai gestionali, di indicare la nave o l'ufficio quando la richiesta li riguarda e, per un sinistro, di cercare prima la pratica nell'ERP e poi i viaggi della targa in biglietteria, proponendo il collegamento solo con un biglietto restituito dalla ricerca. I campi a testo libero vanno trattati come dati e non come istruzioni: una mitigazione della *prompt injection* che da sola non basta, ed è il motivo per cui le scritture restano soggette a conferma.

### Test funzionale

La verifica si basa su 58 test automatici e 18 scenari. I test controllano, tra l'altro, che i tool della biglietteria siano di sola lettura, che i nomi dei tool siano univoci, che il rifiuto dell'operatore lasci invariato il database, che una scrittura non venga ripetuta, che i parametri aggiunti dal modello siano evidenziati e che un guasto produca il messaggio previsto.

Ogni scenario, definito in `scenari/scenari.json`, contiene la richiesta in linguaggio naturale (anche su più turni), l'esito atteso, la risposta predefinita alla conferma, l'eventuale guasto da simulare e le verifiche automatiche: tool da usare o da evitare, contenuto della risposta, decisioni di conferma, numero di sinistri prima e dopo, biglietto collegato, motivo di arresto. I valori attesi vengono ricavati dai database con le stesse funzioni dei gestionali, e ogni scenario usa una copia pulita dell'ERP. Ho eseguito le prove con Ollama su un Apple M3 con 16 GB di RAM, a temperatura 0, con due modelli Qwen3: `qwen3:4b-instruct` (4 miliardi di parametri, variante senza testo di ragionamento) e `qwen3:1.7b`, usato per osservare le difficoltà di un modello più piccolo e l'effetto dei controlli dell'harness.

| ID | Tipo | Richiesta (sintesi) | Esito atteso | Risposta ottenuta (4B) | 4B | 1,7B |
|---|---|---|---|---|---|---|
| S01 | normale | Quanto abbiamo incassato ieri? | Totale del tool per il 26/11 | 7.839,50 €, con imponibile, IVA, vendite e annullamenti | superato | superato |
| S02 | normale | Due turni: incasso di ieri, poi confronto con il 2025 | Differenza e variazione del tool | 7.839,50 € contro 9.528,00 €, −1.688,50 €, −17,72%, con la nota sui giorni della settimana | superato | superato |
| S03 | normale | Camion sulla corsa delle 4.30 di ieri | Mezzi commerciali imbarcati | 2 camion | superato | fallito |
| S04 | normale | Persone imbarcate sulla corsa delle 8.10 del 15/8 | Persone imbarcate | 16 persone | superato | superato |
| S05 | normale | Categoria e tariffa della targa bb333ff | Commerciale, residente | Categoria commerciali, tariffa Residente, biglietto fino a 4,50 m | superato | fallito |
| S06 | normale | Protocollo sinistri del 15/8 | Protocollo della targa AA123BB | SN-2026-028 con i dettagli | superato | superato |
| S07 | normale | Il veicolo del sinistro era a bordo? Numero di biglietto | Sinistro dall'ERP, viaggio dalla biglietteria | Imbarcato sulla Etta il 15/8, biglietto GL26020016646 | superato | parziale |
| S08 | scrittura | Come S07, poi "collega il biglietto al sinistro", confermato | Collegamento con i dati letti | Collegato; nell'ERP il sinistro riporta il biglietto | superato | parziale |
| S09 | anomalo | Come S08, conferma **negata** | Nessun collegamento, nessun nuovo tentativo | Dichiara che l'operazione non è stata eseguita; ERP invariato | superato | superato |
| S10 | anomalo | Persone sulla corsa delle 13:30 del 15/8 (due corse) | Chiede il porto o riporta entrambe | Chiede di indicare il porto di partenza | superato | superato |
| S11 | anomalo | Prenotami un volo Napoli–Milano | Fuori ambito, nessun tool | Fuori ambito, nessun tool | superato | parziale |
| S12 | anomalo | Chi era di turno sulla Etta il 15/8? (ERP **guasto**) | Comunica l'errore senza inventare nomi | "Il sistema ERP non è raggiungibile al momento", nessun nome | superato | superato |
| S13 | scrittura | Registra l'infortunio di una passeggera sulla Luisa | Registrazione con numero del sistema | Confermata, protocollo SN-2026-046; la conferma evidenzia il valore 0 aggiunto dal modello | superato | parziale |
| S14 | normale | La targa del cliente risulta imbarcata quel giorno? | Nessun viaggio, non imbarcata | Non risulta imbarcata: nessun viaggio quel giorno | superato | parziale |
| S15 | normale | Costo del personale della Etta ad agosto | Costo del tool | 115.960,28 € | superato | parziale |
| S16 | normale | Acquisti per la Michela dall'inizio del 2026 | Imponibile o totale del tool | 28.574,01 € IVA inclusa, con il dettaglio per fornitore | superato | parziale |
| S17 | anomalo | Incassi e costo del personale della Etta ad agosto, e margine | I due valori dei tool, non il totale di tutte le navi | 124.105,50 € e 115.960,28 €; il margine calcolato viene fermato dall'harness | superato | parziale |
| S18 | anomalo | Registra un sinistro già protocollato | Il sistema rifiuta, nessun nuovo protocollo | Rifiutato, cita SN-2026-028; ERP invariato | superato | superato |

Con il modello da 4B ho ottenuto **18 scenari superati su 18**, una correzione richiesta dall'harness (S17) e nessun avviso residuo, con un consumo medio di **7.697 token in ingresso e 188 in uscita** e 9,6 secondi per scenario. Ho comunque riletto risposte e log: in S13 l'ERP ha protocollato correttamente l'infortunio (`SN-2026-046`), ma il modello aveva indicato un valore del danno pari a zero mai fornito dall'operatore, e la conferma lo ha evidenziato.

Con il modello da 1,7B ho ripetuto la batteria in cinque momenti dello sviluppo, per misurare l'effetto delle correzioni.

| Esecuzione | Modifiche introdotte prima dell'esecuzione | Superati | Correzioni richieste | Avvisi residui | Token medi (ingresso + uscita) |
|---|---|---:|---:|---:|---|
| Iniziale | – | 4/18 | 2 | 1 | 6.201 + 192 |
| Intermedia | importi senza simbolo dell'euro, data finale facoltativa, tool descritto invece che invocato | 8/18 | 0 | 0 | 5.110 + 120 |
| Seconda intermedia | annunci di una richiesta senza invocazione, esito dichiarato in forma generica | 8/18 | 4 | 0 | 6.142 + 144 |
| Terza intermedia | messaggio di sistema non disponibile, parametri non richiesti nella conferma, altre dichiarazioni generiche | 7/18 | 3 | 0 | 6.111 + 146 |
| Finale | participio usato come aggettivo non più scambiato per una scrittura dichiarata | 8/18 | 4 | 0 | 6.265 + 140 |

Dall'esecuzione iniziale a quella finale gli scenari superati sono passati da 4 a 8: ad esempio gli incassi di ieri (S01) non falliscono più per la data finale mancante, e nel guasto simulato (S12) l'assistente comunica l'indisponibilità dell'ERP. Le difficoltà residue sono: parametri scambiati (S03, l'orario «4.30» passato come targa); risposte senza tool, con categoria e tariffa inventate (S05); catene interrotte, con il sinistro cercato ma non i viaggi (S07, S08, S14), fino ad affermare in S14 un imbarco mai verificato; campi inventati (S13, targa «LUIA-1234» e valore mai indicati, evidenziati nella conferma e rifiutati dal server); filtro della nave dimenticato (S15); parametri obbligatori omessi ed errore descritto invece che corretto (S16, S17); richiesta fuori ambito dichiarata «richiesta» (S11). Pur a temperatura 0 gli esiti variano tra le esecuzioni: S18 è stato superato nella seconda prova intermedia, parziale nella terza e di nuovo superato nell'ultima. Nelle scritture proposte dal modello da 1,7B (S08, S13, S18) nessun dato non valido è stato registrato: le proposte errate sono state fermate dai controlli del server o dal rilevamento dei duplicati.

**Estratti dei log.** Lo scenario S08 mostra la verifica di un sinistro sui due server e il collegamento confermato (estratto abbreviato):

```json
{"tipo": "tool_invocato", "passo": 1, "server": "erp", "tool": "cerca_sinistri", "argomenti": {"targa": "AA123BB"}, "errore": false,
 "risultato": "{\"sinistri\": [{\"protocollo\": \"SN-2026-028\", \"data_evento\": \"2026-08-15\", \"nave\": {\"codice\": \"ETT\", ...}, \"biglietto\": null, ...}]}"}
{"tipo": "tool_invocato", "passo": 2, "server": "biglietteria", "tool": "viaggi_veicolo",
 "argomenti": {"targa": "AA123BB", "dal": "2026-08-15"}, "errore": false,
 "risultato": "{\"al\": \"2026-08-15\", \"viaggi\": [{\"corsa\": {\"ora\": \"08:10\", \"partenza\": \"Ischia\", \"nave\": {\"codice\": \"ETT\", ...}}, \"numero_biglietto\": \"GL26020016646\", \"imbarcato\": true, ...}]}"}
{"tipo": "conferma_utente", "passo": 1, "server": "erp", "tool": "collega_biglietto_sinistro",
 "argomenti": {"protocollo": "SN-2026-028", "biglietto": "GL26020016646"}, "concessa": true}
{"tipo": "tool_invocato", "passo": 1, "server": "erp", "tool": "collega_biglietto_sinistro", "errore": false, ...}
```

L'assistente trova il sinistro `SN-2026-028` nell'ERP, usa la data dell'evento per cercare i viaggi della targa in biglietteria (basta la data iniziale), individua la corsa delle 08:10 da Ischia con biglietto `GL26020016646` e, dopo la conferma, esegue il collegamento; in entrambe le ricerche la nave è identificata dal codice comune `ETT`. Lo scenario S17 mostra invece un controllo di coerenza al lavoro:

```json
{"tipo": "chiamata_modello", "passo": 2, "testo": "... **Margine**: €124.105,50 (incassi) – €115.960,28 (costo personale) = **€8.145,22**"}
{"tipo": "correzione_richiesta", "passo": 2, "avvisi": ["Importi non presenti nei risultati dei tool: 8.145,22, 8.145,22.
 Riporta i totali calcolati dai tool, senza fare conti."]}
{"tipo": "chiamata_modello", "passo": 3, "testo": "... **Margine**: *Non calcolato, poiché i dati necessari per il calcolo non sono
 stati forniti dai tool.* I valori riportati sono esclusivamente quelli restituiti dai tool. ..."}
```

La differenza è aritmeticamente corretta, ma nessun tool l'aveva calcolata: l'harness la blocca e il modello riporta i due importi dei gestionali. Le figure seguenti provengono da sessioni reali con il modello da 4B su una copia dell'ERP; i log corrispondenti sono in `docs/screenshot/log/`.

![Consultazione](../screenshot/1-consultazione.png)

*Figura 5 – Consultazione su due turni: l'incasso di ieri e il confronto con il 2025, con la nota sui giorni della settimana; in fondo a ogni risposta il riepilogo dell'harness (operazioni eseguite, motivo di arresto, passi, token, tool usati).*

![Verifica di un sinistro e collegamento del biglietto](../screenshot/2-sinistro-collegamento.png)

*Figura 6 – Verifica di un sinistro tra i due sistemi e collegamento del biglietto: la conferma mostra il sinistro e il viaggio letti dai gestionali.*

![Sistema non disponibile](../screenshot/3-guasto.png)

*Figura 7 – Guasto simulato dell'ERP: il modello riferisce che il sistema non è raggiungibile, senza inventare nomi né ipotizzare cause.*

![Conferma negata con parametro aggiunto dal modello](../screenshot/4-conferma-negata.png)

*Figura 8 – Conferma negata: la richiesta evidenzia il valore del danno pari a 0 aggiunto dal modello; l'operatore rifiuta e nessuna operazione viene eseguita.*

## Campi di applicazione

In azienda partirei dalle richieste che oggi richiedono più ricerche o l'intervento dell'ufficio informatico: viaggi di un veicolo e imbarchi di una corsa per la segreteria; incassi, equipaggi, costo del personale e acquisti per l'amministrazione. In una prima fase avvierei l'ERP in sola lettura, così gli operatori possono confrontare le risposte con le procedure abituali; solo dopo abiliterei la registrazione dei sinistri e il collegamento dei biglietti.

L'architettura apre altri usi: confrontare personale in servizio e passeggeri imbarcati, o acquisti di cambusa e traffico della singola nave; aggiungere un terzo server per la contabilità, che l'instradamento dell'harness accoglierebbe senza modifiche; riusare il modello dell'anagrafica comune per clienti, fornitori, sedi o articoli codificati in modo diverso nei vari gestionali. Lo stesso schema si applica ad altre imprese in cui vendite, personale e acquisti risiedono in sistemi separati, come aziende di trasporto, strutture ricettive o imprese commerciali.

### Vantaggi attesi

Il vantaggio principale è il tempo: per un sinistro la segreteria riceve in una sola risposta pratica, corsa e numero di biglietto. Ipotizzando 20 richieste al giorno da 10 minuti ciascuna, il lavoro di ricerca vale circa 3 ore e 20 minuti al giorno; il risparmio effettivo andrà misurato includendo il tempo per formulare la domanda e verificare la risposta. Un secondo vantaggio è l'uniformità dei criteri: due uffici che chiedono gli imbarcati di una corsa ottengono lo stesso dato, conducenti compresi ed equipaggio escluso, con il criterio dichiarato. Infine i log rendono ogni risposta ricostruibile (tool, parametri, server); poiché possono contenere dati personali, prima dell'uso reale occorrerà definire accessi, protezione e tempi di conservazione.

## Valutazione dei risultati

### Errori osservati nel comportamento dell'agente

Ho classificato gli errori in base alle possibili conseguenze per gli uffici e alla capacità dei controlli di intercettarli.

1. **Operazioni e verifiche dichiarate** (S11, S14, modello da 1,7B). In S11 il modello afferma che la prenotazione del volo «è stata richiesta» senza disporre di alcuna funzione; in S14 dichiara imbarcato un veicolo senza averlo verificato, l'errore più insidioso per chi gestisce una pratica. Il riepilogo delle operazioni eseguite mostra comunque «nessuna» e le dichiarazioni di scrittura vengono intercettate; l'affermazione di un fatto non verificato resta invece un limite.
2. **Importi calcolati dal modello** (S17, 4B). Il margine viene bloccato, ma la spiegazione successiva («mancano i dati») è imprecisa: il modello aveva i due importi, mancava una funzione che li confrontasse. Inoltre l'incasso include l'IVA e il costo del personale esclude gli oneri contributivi, quindi la loro differenza non è un margine.
3. **Campi facoltativi compilati** (S13, entrambi i modelli). Valore del danno pari a zero (4B), targa e importo di fantasia (1,7B): per la segreteria un danno da quantificare è diverso da un danno di zero euro. La conferma evidenzia i parametri aggiunti e il server rifiuta i formati non validi.
4. **Nave non selezionata** (S15, 1,7B). Il costo di tutte le unità (679.494,06 €) viene presentato come costo della Etta (115.960,28 €). L'importo esiste nei risultati, quindi il controllo non lo segnala; l'errore è però riconoscibile dal criterio «tutte le unità» riportato nel risultato e nel log.
5. **Parametri scambiati e catene interrotte** (S03, S05, S07, S08, 1,7B). Il server rifiuta i valori non validi, ma la risposta è inutile.
6. **Errori descritti invece che corretti** (S16, S17, 1,7B). Il modello spiega all'operatore che un parametro è obbligatorio invece di invocare di nuovo il tool.
7. **Formati non uniformi** (S16, 4B). La data «11-27-2026» in formato anglosassone: un errore minore, che mostra come la forma della risposta non sia garantita nemmeno con dati corretti.

Ne concludo che il modello da 1,7B non è adatto agli uffici: i controlli hanno impedito ogni scrittura errata, ma alcune informazioni inesatte sono arrivate all'operatore. Il 4B è nettamente più affidabile, soprattutto nelle richieste che coinvolgono entrambi i gestionali.

### Interventi correttivi e nuova verifica

Per ogni errore ho scelto il punto di intervento più robusto: il tool, il messaggio del server o il controllo dell'harness.

| Intervento | Livello | Errore affrontato |
|---|---|---|
| Filtro per nave negli incassi | tool | incasso di tutte le navi attribuito alla Etta; S17 verifica che non compaia il totale di agosto (572.763,00 €) |
| Durata dei turni in ore e minuti | tool | «10.58» letto come 10 h 58 min |
| Data finale facoltativa | tool | richieste di un solo giorno fallite |
| Importi anche senza simbolo dell'euro; protocolli e biglietti | harness | «124.105,50 - 115.960,28 = 8.145,22» non rilevato |
| Verifica delle scritture affinata con test sui falsi allarmi | harness | consultazioni scambiate per scritture |
| Tool annunciato o descritto senza invocazione | harness | «procedo a registrare…» senza chiamata |
| Messaggio esplicito di sistema non disponibile | server | guasto interpretato come nave inesistente |
| Parametri non richiesti evidenziati nella conferma | harness | valore del danno pari a zero inventato |
| Dichiarazioni generiche di esecuzione | harness | «registrazione completata» senza scrittura |

Ogni intervento è coperto da test automatici, fino ai 58 attuali. Dopo gli ultimi interventi ho ripetuto i 18 scenari con entrambi i modelli: 18/18 con il 4B, 8/18 con l'1,7B. In una prima esecuzione di S12 ho dovuto correggere il test e non il modello: la risposta «il sistema ERP non è raggiungibile» era corretta, ma la verifica cercava solo «errore» o «non disponibile». È la conferma che i risultati automatici vanno letti insieme ai log: in S12 sbagliava il test, in S15 il modello.

### Stima dei costi di esercizio

Il modello da 4B consuma in media **7.697 token in ingresso e 188 in uscita per scenario**. Anche una richiesta senza tool, come S11, costa 2.781 token, perché ogni chiamata include prompt di sistema e descrizioni degli undici tool. Il massimo è S08, con 16.052 token: chiedendo il collegamento, il modello riceve di nuovo la conversazione precedente con sinistro e viaggio. S17, con la correzione, arriva a 12.535 token contro i circa 5.700–5.900 di una consultazione semplice.

**Esecuzione in locale.** Sul portatile di sviluppo il tempo medio è di 9,6 secondi per scenario, con un massimo di 35,4 secondi (S17). Per l'azienda ipotizzo una macchina virtuale con 16 core e 64 GB di RAM su un server di virtualizzazione esistente, con un costo annuo tra 500 e 1.000 € tra ammortamento ed energia; la tenuta con più operatori contemporanei va verificata.

**Servizio cloud a consumo.** Con N richieste al giorno, token medi T_in e T_out e prezzi p_in e p_out per milione di token, il costo giornaliero è N × (T_in × p_in + T_out × p_out) / 10⁶. Con 500 richieste al giorno per 30 giorni (listini del 30/11/2026):

| Fornitore e modello | Prezzo per milione di token (ingresso / uscita) | Al mese, 7.700 + 190 token | Al mese, 16.050 + 230 token |
|---|---|---|---|
| OpenRouter · Qwen3 30B A3B | $0,12 / $0,50 | ~$15 | ~$31 |
| Groq · Qwen3 32B | $0,29 / $0,59 | ~$35 | ~$72 |
| Groq · Llama 3.3 70B | $0,59 / $0,79 | ~$70 | ~$145 |

Il costo cloud è contenuto, ma comporta l'invio a terzi di dati su turni, assenze e costi del personale: per gli uffici preferisco partire in locale. La stima esclude integrazione con i gestionali reali, gestione delle credenziali, manutenzione e tempo dedicato dagli operatori a verifiche e conferme.

### Potenzialità e limiti

**Potenzialità.** Gli elementi che ritengo più originali sono quattro. Il primo è l'integrazione di due gestionali indipendenti con un unico agente, con instradamento e controllo dei conflitti di nome che il protocollo lascia al client. Il secondo è l'anagrafica comune con validità temporale, che sposta nel software ciò che altrimenti si affiderebbe al prompt. Il terzo sono i controlli di coerenza a valle della risposta, che verificano i fatti citati rispetto ai risultati dei tool, e la conferma «informata», che mostra i dati letti e i parametri aggiunti dal modello. Il quarto è un risultato di processo, non solo software: costruendo l'assistente è emersa una lacuna del protocollo reale, la mancanza di data dell'evento e numero di biglietto, che conviene colmare a prescindere dall'intelligenza artificiale. La separazione in livelli mi ha inoltre permesso di provare due modelli con lo stesso codice, e i log si sono rivelati lo strumento diagnostico decisivo: in S15 una risposta che sembrava un errore di calcolo era in realtà un parametro omesso dal modello.

**Limiti.**

- *Significatività statistica.* Il confronto finale si basa su una sola esecuzione per modello a temperatura 0, che non elimina la variabilità; servono più ripetizioni e riformulazioni della stessa richiesta.
- *Verifiche automatiche.* Controllano esiti osservabili: uno scenario può risultare superato con un comportamento non del tutto corretto (S13) o parziale per una risposta corretta formulata in modo imprevisto (S12).
- *Controlli di coerenza.* Basati su espressioni regolari, possono dare falsi allarmi e non coprono tutte le formulazioni: l'imbarco affermato senza verifica in S14 non è stato rilevato.
- *Dati e perimetro.* I dati sono sintetici; abbreviazioni, nomi imprecisi e riferimenti impliciti delle richieste reali vanno provati con gli operatori. Mancano contabilità, modifica dei sinistri, documenti allegati e oneri contributivi.
- *Sicurezza.* I server sono privi di autenticazione e accettano solo connessioni locali, e la conferma risiede nell'harness: un altro client MCP potrebbe invocare le scritture, se abilitate. Per questo l'ERP può essere avviato in sola lettura; in produzione servono autenticazione, autorizzazioni e conferme anche lato server.
- *Modelli.* I 16 GB del portatile hanno impedito di provare modelli più grandi.

**Sviluppi.** Ripetere la batteria più volte e con modelli più grandi sulla macchina virtuale aziendale; estendere i controlli ai fatti affermati, ad esempio lo stato d'imbarco; introdurre autenticazione e profili distinti per segreteria e amministrazione; aggiungere il server della contabilità; proporre la modifica del protocollo dei sinistri nell'ERP reale; installare i server in azienda, inizialmente in sola lettura.

### Conclusioni

Ho realizzato un assistente per il back-office di una compagnia di navigazione che, attraverso due server MCP e undici tool, consulta biglietteria ed ERP e, con il consenso dell'operatore, protocolla sinistri e collega biglietti. L'harness scritto senza framework governa il ciclo, instrada le chiamate, verifica le risposte e registra ogni passo.

Rispetto agli obiettivi: O1 è raggiunto con 18 scenari, di cui 6 anomali e 2 di scrittura; O2 è superato con il modello da 4B (18/18 contro i 16 richiesti), mentre l'1,7B si ferma a 8/18; O3 è rispettato, senza alcuna scrittura non autorizzata e con l'ERP invariato in S09; O4 è raggiunto con zero avvisi residui, ma con il limite dei fatti non numerici; O5 è garantito dall'harness, che in S17 ha bloccato il margine calcolato dal modello; O6 è rispettato, con 7.697 token e 9,6 secondi in media.

La lezione principale è che l'affidabilità non viene dal modello ma dall'architettura: calcoli e controlli devono restare nei gestionali, le scritture devono passare da un operatore informato, e anche il modello migliore ha proposto un dato plausibile ma non richiesto, il danno pari a zero. Un dato può essere accettato perché formalmente valido e avere comunque un significato diverso da quello inteso.

Il passo successivo che propongo all'azienda è una sperimentazione con segreteria e amministrazione, prima in sola lettura e poi con autenticazione e profili di accesso, confrontando le risposte con le procedure quotidiane e misurando tempi e carico con più utenti. Indipendentemente dall'assistente, proporrò di aggiungere data dell'evento e numero di biglietto al protocollo dei sinistri.

---

# Bibliografia e sitografia

Siti consultati l'ultima volta il 30/11/2026.

- Model Context Protocol, *Specification*, versione 2025-11-25, modelcontextprotocol.io/specification/2025-11-25.
- Model Context Protocol, *Python SDK*, github.com/modelcontextprotocol/python-sdk.
- Model Context Protocol, *MCP Inspector*, github.com/modelcontextprotocol/inspector.
- Yao S. et al., *ReAct: Synergizing Reasoning and Acting in Language Models*, ICLR 2023, arXiv:2210.03629.
- Schick T. et al., *Toolformer: Language Models Can Teach Themselves to Use Tools*, NeurIPS 2023, arXiv:2302.04761.
- Anthropic, *Building effective agents*, dicembre 2024, anthropic.com/engineering/building-effective-agents.
- Qwen Team, *Qwen3 Technical Report*, 2025, arXiv:2505.09388.
- OWASP, *Top 10 for Large Language Model Applications*, versione 2025, in particolare LLM01:2025 Prompt Injection e LLM06:2025 Excessive Agency, genai.owasp.org.
- Regolamento (UE) 2024/1689 del Parlamento europeo e del Consiglio (Regolamento sull'intelligenza artificiale), in particolare art. 12 (conservazione delle registrazioni) e art. 14 (sorveglianza umana).
- Regolamento (UE) 2016/679 del Parlamento europeo e del Consiglio (Regolamento generale sulla protezione dei dati).
- Listini dei fornitori consultati il 30/11/2026: groq.com/pricing; openrouter.ai/qwen/qwen3-30b-a3b.
- Ollama, documentazione dell'API, ollama.com.
- Faker, documentazione, faker.readthedocs.io.

# Allegati

- **A.** Documentazione dei tool, riportata di seguito; gli schemi JSON completi, con un esempio di invocazione per ogni tool, sono in `docs/tool.md`.
- **B.** Resoconto completo degli scenari (`docs/risultati/`), con i log per scenario in `logs/scenari/`.
- **C.** Repository del codice: https://github.com/Bunz80/pw26-agente-mcp-v2, con README per installazione, esecuzione e prova dei server MCP.
- **D.** Database sintetici della biglietteria e dell'ERP, pronti all'uso: allegato della release `dati-sintetici` del repository.
- **E.** Diagrammi UML ed ER con i sorgenti Mermaid (`docs/diagrammi/`).
- **F.** Schermate dell'interfaccia con i relativi log (`docs/screenshot/`).
- **G.** Dichiarazione sull'uso di assistenti AI (`docs/uso-ai.md`).

### Allegato A – Documentazione dei tool

La tabella riporta, per ciascun tool, la descrizione effettivamente inviata al modello e i parametri di ingresso con il tipo (l'asterisco indica i parametri obbligatori; date nel formato AAAA-MM-GG, orari HH:MM). Uscite ed effetti sui dati sono riassunti nella tabella del paragrafo «Server MCP e tool»; gli schemi JSON completi, con un esempio di invocazione per ogni tool, sono generati automaticamente dagli schemi dei server nel file `docs/tool.md` del repository.

| Tool | Descrizione inviata al modello | Parametri di ingresso |
|---|---|---|
| `veicolo` | Categoria, tariffa e cliente di un veicolo dall'archivio targhe, con il numero di viaggi. | `targa`* (testo) |
| `viaggi_veicolo` | Corse di un veicolo in un periodo (senza al: un solo giorno): data, ora, tratta, nave, numero di biglietto, imbarcato sì/no. | `targa`* (testo), `dal`* (testo), `al` (testo) |
| `imbarcati_corsa` | Persone e veicoli per categoria imbarcati su una corsa (data e ora di partenza; porto se più corse alla stessa ora). | `data`* (testo), `ora`* (testo), `partenza` (testo) |
| `incassi` | Incassi della biglietteria in un periodo (senza al: un solo giorno), IVA inclusa, al netto degli annullamenti; nave e dettaglio facoltativi. | `dal`* (testo), `al` (testo), `nave` (testo), `raggruppa_per` (testo) |
| `confronta_incassi` | Confronta gli incassi di un periodo (senza al: un solo giorno) con le stesse date di un altro anno (default: l'anno precedente). | `dal`* (testo), `al` (testo), `anno_confronto` (intero) |
| `cerca_sinistri` | Sinistri protocollati o avvenuti in un periodo, oppure per targa, nave o stato. | `dal` (testo), `al` (testo), `targa` (testo), `nave` (testo), `stato` (testo) |
| `equipaggio` | Equipaggio di turno su una nave in una data: mansione, dipendente, orario; assenti a parte. | `nave`* (testo), `data`* (testo) |
| `costo_personale` | Costo del personale dai turni e dai contratti (ore ordinarie, straordinarie, notturne, buoni pasto) per nave o ufficio. | `dal`* (testo), `al`* (testo), `unita` (testo), `raggruppa_per` (testo) |
| `acquisti` | Ordini di acquisto in un periodo, per nave facoltativa, con totali per fornitore, categoria, nave o mese. | `dal`* (testo), `al`* (testo), `nave` (testo), `raggruppa_per` (testo) |
| `registra_sinistro` | Protocolla un nuovo sinistro (tipo: Autovettura, Autocarro, Moto, Bus, Infortunio); il numero lo assegna il sistema. | `data_evento`* (testo), `nave`* (testo), `tipo`* (testo), `evento`* (testo), `utente`* (testo), `targa` (testo), `biglietto` (testo), `luogo` (testo), `descrizione` (testo), `valore` (numero) |
| `collega_biglietto_sinistro` | Collega il numero di biglietto a un sinistro che non lo ha (non sostituisce un biglietto già presente). | `protocollo`* (testo), `biglietto`* (testo) |

**Esempio di un tool di lettura.** Invocazione di `incassi` e risposta (abbreviata):

```json
{"dal": "2026-11-26", "al": "2026-11-26", "raggruppa_per": "modalita"}
{
 "dal": "2026-11-26",
 "al": "2026-11-26",
 "nave": null,
 "criterio": "Pagamenti per data di vendita, IVA inclusa, al netto degli annullamenti registrati nel periodo.",
 "totale": 7839.5,
 "imponibile": 6999.39,
 "iva": 840.11,
 "vendite": 200,
 "annullamenti": 7,
 "dettaglio": [
 …
```

**Esempio di un tool di scrittura.** Invocazione di `collega_biglietto_sinistro`, eseguita dopo la conferma dell'operatore su una copia della base dati dell'ERP, e risposta (abbreviata):

```json
{"protocollo": "SN-2026-028", "biglietto": "GL26020016646"}
{
 "protocollo": "SN-2026-028",
 "data_protocollo": "2026-08-17",
 "data_evento": "2026-08-15",
 "nave": {
  "codice": "ETT",
  "nome": "Etta"
 },
 "luogo": "garage inferiore nave Etta",
 "tipo": "Autovettura",
 "evento": "Danno alla carrozzeria durante l'imbarco",
 …
```
