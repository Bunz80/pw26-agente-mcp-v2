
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

La realizzazione di questo progetto mi ha permesso di mettere insieme diverse conoscenze acquisite durante il percorso universitario e di integrarle con le competenze maturate nel corso della mia esperienza lavorativa.

Occupandomi da diversi anni della gestione dei sistemi informatici aziendali, ho avuto modo di affrontare molte delle tematiche trattate durante il corso di laurea e di approfondirne gli aspetti teorici. In particolare, per la realizzazione di questo progetto mi sono state utili le conoscenze relative alla programmazione, alle basi di dati e all'integrazione tra sistemi informativi.

**Programmazione 2.** Ho utilizzato i principi della programmazione orientata agli oggetti per organizzare il codice. Ho suddiviso le funzionalità dei due gestionali nelle classi `Biglietteria` ed `Erp`, affidando alla classe `Raccordo` il compito di mettere in relazione i dati delle navi. La classe `Agente` gestisce il funzionamento dell'assistente. Attraverso la classe astratta `FornitoreModello` ho applicato i concetti di astrazione e polimorfismo, con la possibilità di cambiare il modello di intelligenza artificiale senza modificare la classe `Agente`.

**Basi di dati.** Per la progettazione dei due database relazionali, composti rispettivamente da 28 tabelle per la biglietteria e 15 per l'ERP, ho utilizzato il modello entità-relazione. Ho inoltre utilizzato le query SQL di aggregazione per il calcolo degli incassi e dei costi e le transazioni per la gestione del protocollo. Ad esempio, se la registrazione di un sinistro non va a buon fine, deve essere annullato anche l'incremento del numero progressivo.

**Ingegneria del software.** Ho applicato le metodologie studiate per organizzare le diverse fasi del progetto, dall'analisi delle esigenze degli uffici allo sviluppo e alla verifica delle funzionalità. Ho utilizzato diagrammi UML ed ER e predisposto 58 test automatici e 18 scenari di verifica.

**Algoritmi e strutture dati.** Ho applicato i concetti studiati nella realizzazione del ciclo di funzionamento dell'agente e nella gestione della tabella che associa ogni funzione al relativo server. Ho inoltre previsto delle condizioni di arresto per evitare che l'agente ripeta più volte la stessa operazione senza ottenere un risultato. Un'altra applicazione riguarda il calcolo delle ore notturne. Nel caso di un turno che inizia la sera e termina il giorno successivo, ho dovuto suddividere le ore di lavoro in base alle fasce orarie previste dal contratto.

**Architettura dei calcolatori.** Le conoscenze relative ai processori, alla RAM e alle GPU mi sono state utili per comprendere i requisiti hardware necessari all'esecuzione dei modelli in locale. Durante la sperimentazione ho potuto osservare come le risorse disponibili influiscano sui tempi di risposta e sulla scelta del modello.

**Reti di calcolatori e Cybersecurity.** Ho previsto che l'intelligenza artificiale possa accedere esclusivamente alle funzionalità messe a disposizione dai due server MCP, senza accesso diretto ai database. La biglietteria è aperta in sola lettura, l'ERP può essere avviato senza le funzioni di modifica e i server ascoltano di default solo sull'indirizzo locale. Ho inoltre considerato il rischio che un testo presente nei dati, ad esempio la descrizione di un sinistro, venga interpretato dal modello come un'istruzione.

**Programmazione distribuita e cloud computing.** Ho utilizzato un'architettura client-server con due server distinti, ciascuno avviabile come processo locale o come servizio HTTP, e un unico client che li utilizza insieme. Ho valutato le differenze tra esecuzione locale e servizi cloud, considerando prestazioni, costi e riservatezza.

**Tecnologie web.** Le conoscenze relative alle API, a HTTP e al formato JSON mi hanno permesso di comprendere e utilizzare il protocollo MCP, basato su JSON-RPC, e il trasporto HTTP dei server.

**Calcolo delle probabilità e statistica.** Ho utilizzato alcuni concetti statistici per generare dati simulati, tenendo conto della stagionalità, della composizione delle vendite e della durata dei turni. Ho inoltre considerato i limiti di una valutazione basata su soli 18 scenari.

**Diritto per le aziende digitali.** Ho tenuto conto della protezione dei dati personali e della riservatezza delle informazioni aziendali. Il tema è particolarmente delicato, perché l'ERP contiene dati dei dipendenti: turni, assenze e costi. Ho utilizzato esclusivamente dati simulati e valutato le problematiche che potrebbero derivare dall'utilizzo di servizi esterni.

**Strategia, organizzazione e marketing.** Ho analizzato il lavoro degli uffici di segreteria e di amministrazione, individuando le attività che richiedono di consultare più sistemi per rispondere a una sola domanda, con l'obiettivo di ridurre i tempi e gli errori.

**Corporate planning e valore d'impresa.** Ho considerato le analisi che l'amministrazione svolge abitualmente, come gli incassi, il costo del personale per nave e gli acquisti, e ho valutato i costi di esercizio dell'assistente in rapporto al tempo che potrebbe far risparmiare.

Nel complesso, il progetto mi ha dato la possibilità di applicare le conoscenze universitarie a una problematica concreta, legata al settore in cui lavoro.

## Fasi di lavoro e relativi tempi di implementazione per la predisposizione dell'elaborato

Per organizzare il lavoro sono partito dalle richieste che la segreteria e l'amministrazione rivolgono abitualmente all'ufficio informatico.

Conoscendo i gestionali utilizzati in azienda, ho potuto individuare quali informazioni fossero già disponibili, come venissero calcolati gli importi e in quali casi fosse necessario consultare entrambi i sistemi.

Una volta definite le funzionalità, ho iniziato a sviluppare i diversi componenti del sistema, verificandone progressivamente il funzionamento.

| Fase | Attività | Impegno stimato |
|---|---|---:|
| 1 | Analisi delle esigenze di segreteria e amministrazione e studio dell'uso di più server MCP | 8 ore |
| 2 | Progettazione dei due database, dell'anagrafica comune delle navi e generazione dei dati simulati | 6 ore |
| 3 | Sviluppo dei due server MCP e delle relative funzioni | 4 ore |
| 4 | Adattamento del sistema di controllo dell'agente (harness) a più server | 3 ore |
| 5 | Esecuzione dei test e degli scenari, correzione degli errori | 6 ore |
| 6 | Realizzazione dei diagrammi UML ed ER e delle schermate | 2 ore |
| 7 | Stesura e revisione della relazione | 24 ore |
| 8 | Preparazione dell'elaborato e dei dati per la consegna | 3 ore |
| | **Totale** | **56 ore** |

Durante lo sviluppo ho utilizzato Git e GitHub per conservare le diverse versioni del codice e tenere traccia delle modifiche apportate.

L'esperienza maturata nello sviluppo di applicazioni aziendali, la conoscenza dei sistemi in uso e l'utilizzo di strumenti di intelligenza artificiale a supporto della programmazione mi hanno consentito di ridurre i tempi di sviluppo.

### Difficoltà incontrate e soluzioni adottate

Le prime difficoltà che ho incontrato hanno riguardato la gestione dei dati della biglietteria e dell'ERP. Altre sono emerse durante le prove con i due modelli di intelligenza artificiale.

**Identificazione della stessa nave nei due gestionali**

Per chi lavora in azienda è normale fare riferimento a una nave indicandone semplicemente il nome. Dal punto di vista informatico, però, la stessa nave viene identificata in maniera diversa a seconda del gestionale utilizzato.

Nella biglietteria ogni nave ha un identificativo numerico e il nome è registrato in maiuscolo. Nell'ERP, per la gestione dei turni, la nave è un'unità lavorativa con un proprio codice, mentre per gli acquisti può avere uno o più magazzini di bordo.

Inizialmente avevo preso in considerazione la possibilità di indicare queste corrispondenze nelle istruzioni da fornire al modello. Ho preferito gestirle direttamente nel software, realizzando un'anagrafica comune, esterna ai due gestionali. In questo modo, qualunque sia il sistema consultato, l'assistente riceve sempre lo stesso codice e lo stesso nome per ciascuna nave.

**Generazione di dati coerenti tra due sistemi**

Dovendo simulare l'attività di una compagnia di navigazione, ho dovuto tenere conto anche della relazione tra le corse effettuate, i turni del personale e i sinistri. Ad esempio, se per una determinata giornata non avevo previsto corse per una nave, nella simulazione non dovevo generare turni di imbarco per il relativo equipaggio.

Ho quindi generato prima i dati della biglietteria e successivamente quelli dell'ERP. Per i turni ho fatto riferimento alle corse e per la maggior parte dei sinistri che riguardano i veicoli ho utilizzato i viaggi presenti nella biglietteria. I primi test mi hanno permesso di individuare e correggere alcune incongruenze.

**Calcolo degli incassi per singola nave**

Durante una delle prime prove ho chiesto all'assistente quanto avesse incassato la nave Etta nel mese di agosto e quale fosse stato il costo del relativo personale. Controllando la risposta mi sono accorto che l'importo indicato per la Etta corrispondeva all'incasso di tutte le navi.

La funzione che avevo realizzato permetteva di selezionare il periodo, ma mancava la possibilità di specificare la nave. Il modello utilizzava il primo totale disponibile. Ho quindi aggiunto il parametro facoltativo `nave`, in modo che sia la funzione della biglietteria a selezionare le corse della nave.

**Durata dei turni in ore decimali**

Un altro problema si è presentato con la durata dei turni, che nell'ERP viene espressa in ore decimali. Ad esempio, il modello interpretava il valore `10.58` come 10 ore e 58 minuti. La parte decimale, moltiplicata per 60, corrisponde invece a circa 35 minuti. Ho quindi modificato la funzione `equipaggio` in modo da restituire direttamente la durata del turno in ore e minuti.

**Mancata esecuzione delle funzioni**

In alcuni casi, chiedendo informazioni su un veicolo, ricevevo come risposta «è necessario chiamare il tool `veicolo`». L'assistente aveva individuato la funzione da utilizzare, ma si fermava senza eseguire la ricerca. Ho quindi inserito nell'harness un controllo che in questi casi richiede al modello di completare l'operazione.

La prima versione del controllo produceva falsi allarmi, perché alcuni nomi delle funzioni, come `veicolo` ed `equipaggio`, sono anche parole italiane di uso comune. Ho quindi reso il controllo più preciso e ho trasformato i casi incontrati in test automatici.

**Controlli sulle risposte dell'assistente**

Una delle verifiche che ho previsto riguarda le operazioni che l'assistente dichiara di aver eseguito. Ho dovuto però distinguere il caso in cui l'operatore chiede di registrare un nuovo sinistro da quello in cui richiede informazioni su un sinistro già protocollato.

Ad esempio, la frase «il sinistro è stato registrato con protocollo SN-2026-002» può essere la risposta corretta a una semplice consultazione. Inizialmente il controllo segnalava un errore anche in questo caso e per espressioni come «il biglietto associato è…». Ho modificato il controllo e inserito queste frasi tra i test automatici.

**Mancata disponibilità di un gestionale**

Per verificare come si comportasse l'assistente in caso di problemi di collegamento, ho simulato l'indisponibilità dell'ERP durante una richiesta relativa all'equipaggio. Inizialmente, ricevendo un messaggio di errore generico, il modello ipotizzava che la nave indicata non fosse presente nell'anagrafica.

Ho quindi modificato il messaggio restituito dal server, specificando che il sistema non era raggiungibile e che la richiesta non era stata elaborata. I dettagli tecnici dell'errore rimangono nel log del server.

**Limiti delle risorse hardware**

Per la sperimentazione ho utilizzato un computer portatile dotato di 16 GB di memoria RAM. Per questo ho scelto modelli di piccole dimensioni, eseguibili in locale, e ho contenuto la quantità di informazioni restituite dalle funzioni, in modo da non saturare la memoria e la finestra di contesto del modello.

Queste prove mi sono state utili anche per rivedere alcune delle funzioni che avevo sviluppato. Nel caso degli incassi e della durata dei turni, ad esempio, è stato sufficiente modificare i parametri della funzione o il formato del risultato per semplificare il lavoro dell'assistente.

## Risorse e strumenti impiegati

Per la realizzazione del progetto ho utilizzato diverse risorse, consultando documentazione tecnica, pubblicazioni e materiale disponibile online.

Ho cercato di privilegiare tecnologie open source, facilmente reperibili e utilizzabili anche in un contesto aziendale, senza introdurre necessariamente ulteriori costi di licenza.

### Fonti documentali

Per comprendere il funzionamento del protocollo MCP ho consultato principalmente la documentazione ufficiale e il codice della libreria per Python, in particolare per la gestione di più server da parte di un unico client.

Ho inoltre approfondito il funzionamento degli agenti basati sull'intelligenza artificiale, prendendo come riferimento il modello ReAct, che prevede un ciclo nel quale l'agente analizza la richiesta, esegue un'operazione, ne valuta il risultato e decide come proseguire.

Per gli aspetti legati alla sicurezza ho consultato la documentazione OWASP relativa ai rischi delle applicazioni basate sui modelli linguistici, con particolare attenzione all'eccessiva autonomia dell'agente e alle istruzioni nascoste nei dati.

Ho preso in considerazione anche il Regolamento europeo sull'intelligenza artificiale (AI Act), con particolare attenzione agli aspetti relativi al controllo umano e alla tracciabilità delle operazioni, e il Regolamento generale sulla protezione dei dati, dato che l'ERP contiene dati dei dipendenti.

Tutte le fonti consultate sono riportate nella bibliografia.

### Software e tecnologie utilizzate

| Strumento | Utilizzo e motivazione della scelta |
|---|---|
| Python 3.12 | Linguaggio di programmazione scelto per l'ampia disponibilità di librerie dedicate all'intelligenza artificiale e al protocollo MCP. |
| uv | Gestione delle librerie e dell'ambiente di sviluppo. |
| SQLite | Database relazionale che non richiede l'installazione di un server dedicato, permette di creare facilmente copie dei dati per i test e di aprire la biglietteria in sola lettura. |
| Faker | Generazione di dati di fantasia, come nominativi di dipendenti e clienti, fornitori, targhe e sinistri. |
| SDK MCP | Libreria ufficiale utilizzata per implementare i due server e il client MCP. |
| Pydantic | Definizione e controllo dei dati scambiati tra i diversi componenti del sistema. |
| HTTPX | Comunicazione con i servizi che mettono a disposizione i modelli di intelligenza artificiale. |
| Ollama | Esecuzione dei modelli di intelligenza artificiale direttamente sul computer, senza ricorrere a servizi cloud. |
| Qwen3 | Famiglia di modelli linguistici utilizzata durante i test in locale. |
| Pytest | Realizzazione ed esecuzione dei test automatici. |
| MCP Inspector | Verifica dei due server MCP indipendentemente dall'harness. |
| Mermaid | Realizzazione dei diagrammi UML ed ER. |
| Git e GitHub | Gestione delle versioni del codice sorgente e della documentazione del progetto. |

Come previsto dalla traccia, non ho utilizzato framework per la gestione degli agenti, come LangChain, LangGraph, CrewAI o AutoGen.

Ho sviluppato direttamente il sistema di controllo dell'agente, in modo da comprenderne meglio il funzionamento e poter intervenire sulle singole operazioni.

Ho potuto così seguire le singole chiamate ai due server e risalire più facilmente alla causa degli errori. In particolare, ho gestito direttamente nel codice sia l'instradamento delle richieste sia il controllo dei nomi delle funzioni disponibili sui due server.

### Origine e generazione dei dati

Per la progettazione dei database sono partito dalla struttura dei gestionali che conosco grazie alla mia attività lavorativa: un gestionale di biglietteria marittima e un ERP aziendale.

Ho selezionato le tabelle necessarie alla realizzazione del progetto, mantenendo i nomi delle tabelle e delle colonne originali, e ho ripreso le codifiche (ad esempio le causali dei turni e i tipi di sinistro) e le regole di calcolo e di numerazione.

Per le informazioni relative ai porti, alle tratte e agli orari ho utilizzato come riferimento informazioni di pubblico dominio. I nomi delle navi sono stati sostituiti con nomi di fantasia e i prezzi sono stati modificati casualmente, con una variazione fino all'8%. Gli orari del 2025 sono quelli del 2026 spostati di 364 giorni, in modo da mantenere lo stesso giorno della settimana.

Per generare le vendite, i dipendenti, i contratti, i turni, i sinistri e gli ordini di acquisto ho utilizzato la libreria Faker, insieme ad alcune procedure sviluppate appositamente per riprodurre le caratteristiche dell'attività di una compagnia di navigazione. Le vendite sono calibrate su statistiche aggregate e anonime, come la quota di vendite di ciascun mese e la composizione per tipologia di biglietto. I costi orari, le maggiorazioni e le quantità degli acquisti sono dimostrativi.

Ho previsto due veicoli fissi, con targhe di fantasia, per rendere riproducibili gli scenari: un'autovettura imbarcata su una corsa del 15 agosto 2026 e coinvolta in un sinistro, e un mezzo commerciale di un residente che viaggia ogni lunedì di novembre.

Nei database utilizzati per il progetto non sono presenti dati personali reali né informazioni aziendali riservate. Gli indirizzi e-mail utilizzano il dominio riservato ai test `@esempio.test`.

### Utilizzo dell'intelligenza artificiale durante lo sviluppo

Durante la realizzazione del progetto ho utilizzato Claude Code, un assistente di programmazione basato sull'intelligenza artificiale, come supporto allo sviluppo del software e alla predisposizione della documentazione.

Ho definito gli obiettivi del progetto, le domande a cui l'assistente avrebbe dovuto rispondere, la struttura dei dati, la corrispondenza tra i due sistemi e le regole di calcolo, facendo riferimento alla mia esperienza professionale.

L'assistente mi ha supportato nella scrittura del codice, nell'individuazione degli errori e nella preparazione delle prime bozze della documentazione. Ho utilizzato assistenti di intelligenza artificiale anche per la revisione linguistica e stilistica del testo finale di questa relazione, di cui ho verificato i contenuti sul codice e sui risultati delle prove.

Ho verificato il funzionamento del software attraverso test ed esecuzioni reali, analizzando i risultati e apportando le correzioni necessarie.

Ritengo che l'utilizzo di questi strumenti rappresenti un'evoluzione del modo di sviluppare software, ma che rimangano fondamentali le competenze dello sviluppatore, la conoscenza del problema da risolvere e la capacità di verificare i risultati prodotti.

Le modalità di utilizzo dell'intelligenza artificiale sono riportate anche nel documento `docs/uso-ai.md`, presente nel repository del progetto.

---

# PARTE SECONDA – PREDISPOSIZIONE DELL'ELABORATO

## Obiettivi del progetto

Con questo progetto ho voluto verificare in che modo l'intelligenza artificiale possa essere di supporto al lavoro della segreteria e dell'amministrazione di una compagnia di navigazione.

Una delle richieste che ho preso in considerazione riguarda la gestione dei sinistri. Se un cliente segnala un danno alla propria autovettura, la segreteria deve poter verificare se, nel giorno indicato, il veicolo era effettivamente imbarcato e con quale biglietto aveva viaggiato.

I dati del sinistro sono presenti nell'ERP, mentre quelli relativi alla vendita del biglietto e al check-in sono disponibili nella biglietteria. Mi interessava quindi capire se, partendo da un'unica richiesta dell'operatore, l'assistente fosse in grado di consultare entrambi i gestionali attraverso il protocollo MCP, senza accedere direttamente ai database.

Per la biglietteria ho individuato cinque funzionalità che permettono di consultare i dati di un veicolo e i relativi viaggi, verificare gli imbarchi di una corsa, calcolare gli incassi di un periodo e confrontarli con quelli dell'anno precedente.

Per l'ERP ho previsto la ricerca dei sinistri, la consultazione dell'equipaggio di una nave in una determinata giornata, il calcolo del costo del personale e la consultazione degli acquisti. Ho inoltre previsto la possibilità di protocollare un sinistro e di associarvi il numero del biglietto.

Delle undici funzionalità realizzate, solo queste ultime due consentono di scrivere nell'ERP. Ho limitato le operazioni alla registrazione di un nuovo protocollo e alla compilazione di un campo ancora vuoto. L'assistente non può cancellare o sovrascrivere dati, effettuare pagamenti o modificare importi.

Un altro aspetto che ho ritenuto importante riguarda il controllo delle operazioni. Ho sviluppato un sistema, denominato *harness*, che gestisce le richieste dell'assistente, verifica la corrispondenza di alcuni dati riportati nelle risposte con quelli restituiti dai gestionali e richiede la conferma dell'operatore prima di procedere con una registrazione. Le attività vengono riportate in appositi log.

Infine, ho sperimentato modelli di intelligenza artificiale di piccole dimensioni, valutando la possibilità di eseguirli direttamente sull'infrastruttura aziendale.

| Richiesta della traccia | Come è soddisfatta | Dove |
|---|---|---|
| Back-end con base dati relazionale e dati sintetici | Due database SQLite: biglietteria (28 tabelle, circa 240.000 vendite e 308.000 righe su 28.890 corse del 2025 e del 2026) ed ERP (15 tabelle, 180 dipendenti, 61.208 turni, 95 sinistri, 439 ordini); anagrafica comune delle navi | `src/pw26/biglietteria`, `src/pw26/erp`, `data/raccordo` |
| Server MCP con almeno 4 tool, almeno 1 di scrittura | Due server, 11 tool: `golfo-biglietteria` con 5 tool di lettura, `golfo-erp` con 4 di lettura e 2 di scrittura (`registra_sinistro`, `collega_biglietto_sinistro`) | `src/pw26/mcp_server` |
| Ciclo con massimo di iterazioni e arresti espliciti | 4 motivi di arresto: risposta finale, limite di passi, errori consecutivi, modello non disponibile | `harness/agente.py` |
| Gestione di tool non disponibili, falliti, parametri non validi | Messaggio di errore restituito al modello, conteggio degli errori consecutivi, guasti simulati per i test | `harness/agente.py`, `mcp_server/comune.py` |
| Conferma prima delle scritture | Richiesta per ogni tool che il server non dichiara di sola lettura, con il riscontro dei dati letti e l'evidenza dei parametri aggiunti dal modello | `harness/agente.py`, `harness/cli.py` |
| Log strutturato di ogni passo con i token | File JSONL per sessione, 11 tipi di evento, con il server che ha eseguito ogni tool | `harness/registro.py` |
| Astrazione dal modello | Classe astratta e 3 fornitori, scelta con una variabile d'ambiente | `harness/modello.py` |
| Interfaccia minimale | Riga di comando interattiva o a richiesta singola | `harness/cli.py` |
| Almeno 10 scenari, anche anomali | 18 scenari (10 normali, 2 di scrittura, 6 anomali), verifiche automatiche, resoconto generato | `scenari/`, `docs/risultati` |
| Diagrammi UML ed ER | Casi d'uso, classi, sequenza, ER | `docs/diagrammi` |

La possibilità di eseguire il modello in locale è di particolare interesse per l'azienda, in quanto consentirebbe di elaborare anche le informazioni relative ai dipendenti all'interno della propria infrastruttura informatica.

## Contestualizzazione

### Contesto teorico

Negli ultimi anni l'intelligenza artificiale ha avuto una rapida evoluzione, passando dalla generazione di testi alla possibilità di interagire con applicazioni e sistemi informatici.

Un modello linguistico (LLM) normalmente riceve una richiesta e restituisce una risposta. Attraverso apposite funzioni è possibile estendere le sue capacità, consentendogli di consultare informazioni ed eseguire operazioni su sistemi esterni.

Nel caso del mio progetto, l'intelligenza artificiale non deve conoscere a priori gli incassi, i turni o i sinistri, ma deve recuperare queste informazioni dai gestionali. Soprattutto, non deve calcolarle: totali, differenze, costi e numeri di protocollo sono prodotti dal codice dei gestionali, e il modello si limita a sceglierli e a riportarli.

#### Model Context Protocol (MCP)

MCP è un protocollo che permette di mettere in comunicazione applicazioni di intelligenza artificiale con servizi esterni attraverso un'interfaccia standard. Il suo funzionamento può essere paragonato, per alcuni aspetti, a quello delle API.

Attraverso un server MCP è possibile mettere a disposizione una serie di funzioni, chiamate tool, specificando per ciascuna lo scopo, i parametri necessari e alcune caratteristiche, ad esempio se modifica o meno i dati.

Se l'amministrazione chiede quanto si è incassato ieri, l'assistente può utilizzare la funzione degli incassi, ottenere il totale calcolato dalla biglietteria e formulare una risposta. Per verificare un sinistro può utilizzare più funzioni in sequenza, prima sull'ERP e poi sulla biglietteria.

Un aspetto importante per questo progetto è che un'applicazione può collegarsi contemporaneamente a più server MCP. È la situazione tipica di un'impresa, nella quale ogni sistema informativo può esporre il proprio server, gestito da chi conosce quel sistema. Il protocollo però non stabilisce cosa fare quando due server espongono una funzione con lo stesso nome, né come riconoscere che due sistemi parlano della stessa entità: sono responsabilità dell'applicazione che li utilizza.

#### Il sistema di controllo dell'agente (harness)

Uno degli aspetti che ho ritenuto più importanti è il controllo delle operazioni eseguite dall'intelligenza artificiale. Un modello linguistico può commettere errori, interpretare male una richiesta o fornire informazioni non corrette.

Per questo motivo ho sviluppato un harness, ovvero un sistema che gestisce la comunicazione tra il modello e i server MCP, controlla gli errori, limita il numero di operazioni e richiede l'autorizzazione dell'operatore prima di modificare i dati.

Nel mio caso l'harness deve anche individuare a quale dei due server inoltrare la richiesta. Una volta ottenuta la risposta del modello, verifica che gli importi, i numeri di protocollo, i numeri di biglietto e gli orari riportati siano presenti tra i dati restituiti dalle funzioni. Un importo può sembrare plausibile anche quando è sbagliato, come ho avuto modo di verificare durante le prove sugli incassi.

Le operazioni vengono registrate attraverso appositi log. Non ritengo opportuno affidare completamente a un modello linguistico la responsabilità di operazioni che potrebbero avere conseguenze sull'attività aziendale. L'intelligenza artificiale deve rappresentare uno strumento di supporto, mentre il controllo deve rimanere affidato al software e, quando necessario, all'operatore.

### Contesto applicativo

Il progetto prende spunto dalla mia esperienza lavorativa presso una compagnia di navigazione di medie dimensioni, nella quale lavoro da oltre vent'anni e ricopro il ruolo di responsabile dei sistemi informatici.

La compagnia opera principalmente nel Golfo di Napoli, garantendo collegamenti marittimi tra Napoli, Pozzuoli, Ischia e Procida. Dispone di una flotta composta da 8 navi ed effettua circa 9.000 collegamenti all'anno, trasportando mediamente 1.800.000 passeggeri e 450.000 veicoli.

L'attività è caratterizzata da una forte stagionalità, con un notevole aumento del traffico durante il periodo estivo. Nei mesi estivi aumentano non solo le vendite, ma anche il personale imbarcato, gli acquisti per le navi e, inevitabilmente, le segnalazioni di danni e di infortuni.

Nel corso degli anni l'azienda ha investito nella digitalizzazione dei propri servizi, con l'obiettivo di migliorare l'organizzazione interna e offrire nuovi servizi alla clientela: la vendita online, l'applicazione per i clienti, il fast check-in con terminali palmari e un ERP sviluppato internamente per la gestione del personale, del protocollo e degli acquisti.

L'idea di integrare l'intelligenza artificiale nasce dalla volontà di proseguire questo percorso di digitalizzazione, partendo questa volta dagli uffici interni.

#### I sistemi informativi dell'impresa

I sistemi informativi principali dell'azienda sono tre:

- la **biglietteria**, che gestisce corse, listini, vendite, check-in e pagamenti, e alimenta tutti i canali di vendita: sportelli, totem, sito web, call center, agenzie collegate tramite API e applicazione mobile;
- l'**ERP**, che gestisce il personale (contratti con il costo orario, turni di tutte le unità lavorative, straordinari e buoni pasto), il protocollo dei documenti, compresa la sezione dei sinistri, e gli acquisti con i magazzini di bordo e di terra;
- la **contabilità**, che riceve i dati della biglietteria e dell'ERP.

La biglietteria e l'ERP sono stati sviluppati in momenti diversi. Questo comporta, ad esempio, che per conoscere gli incassi, il costo del personale e gli acquisti relativi alla stessa nave occorre risalire alle corse effettuate, all'unità lavorativa e ai magazzini di bordo. I due gestionali non hanno un'anagrafica comune delle navi.

Attualmente in azienda stiamo ancora introducendo la gestione dei turni tramite l'ERP. Per la realizzazione del progetto ho ipotizzato che questa fase fosse già conclusa e che i turni del personale delle navi, delle biglietterie e degli uffici fossero tutti disponibili nel gestionale.

#### La segreteria, l'amministrazione e l'integrazione dell'intelligenza artificiale

Per buona parte delle attività quotidiane la segreteria e l'amministrazione utilizzano le funzionalità già presenti nei gestionali. Capita però che, per rispondere a una richiesta, sia necessario consultare più schermate, confrontare i dati dei due sistemi oppure richiedere all'ufficio informatico un'estrazione specifica.

È il caso, ad esempio, della gestione dei sinistri da parte della segreteria. Nell'ERP vengono protocollate sia le segnalazioni di danni ai veicoli sia quelle relative agli infortuni dei passeggeri. Per risalire al biglietto di un veicolo occorre effettuare una ricerca per targa nella biglietteria e controllare la data, la nave e l'avvenuto check-in.

Tra le richieste della segreteria ho preso in considerazione le seguenti.

- "Ho bisogno del protocollo sinistri del 15 agosto";
- "La targa del sinistro era imbarcata quel giorno? Dammi il numero di biglietto";
- "Quante persone erano imbarcate sulla corsa delle 8.10 del 15 agosto?";
- "Che categoria e che tariffa ha questa targa?".

L'amministrazione consulta periodicamente gli incassi, li confronta con quelli dell'anno precedente e verifica il traffico commerciale, il costo del personale e gli acquisti delle singole unità lavorative. Di seguito riporto alcuni esempi di richieste.

- "Quanto abbiamo incassato ieri? Me lo confronti con il 2025?";
- "Quanti camion abbiamo portato sulla corsa delle 4.30 di ieri?";
- "Quanto ci è costato il personale della nave Etta ad agosto?".

Partendo da queste richieste ho sviluppato due server MCP, uno per ciascun gestionale. In questo modo l'operatore può formulare la domanda come farebbe normalmente con un collega e, nel caso della segreteria, può anche autorizzare la registrazione di un sinistro o il collegamento del relativo biglietto.

Ho ritenuto opportuno iniziare la sperimentazione dagli uffici interni. Chi si occupa quotidianamente di queste attività conosce i dati, può verificarli direttamente sul gestionale e può segnalare eventuali incongruenze nelle risposte dell'assistente.

#### Ambiente di sviluppo e simulazione

Per sviluppare il progetto senza intervenire direttamente sui sistemi aziendali, ho creato un ambiente di test che riproduce le principali funzionalità dei due gestionali.

Ho ipotizzato una compagnia denominata Golfo Linee Marittime, con 12 navi nell'anagrafica comune e collegamenti tra Napoli, Pozzuoli, Ischia, Casamicciola e Procida, prendendo come riferimento l'organizzazione dell'azienda presso cui lavoro.

Ho realizzato due database separati, come nei sistemi reali, generati con un seme fisso per ottenere sempre gli stessi dati. La biglietteria contiene 28.890 corse del 2025 e del 2026, circa 240.000 vendite con oltre 308.000 righe e circa 29.000 targhe di veicoli. L'ERP contiene 180 dipendenti con il relativo contratto, 61.208 turni di lavoro, 95 sinistri protocollati nel 2025 e nel 2026, 20 fornitori e 439 ordini di acquisto distribuiti su 18 magazzini.

La data di riferimento dei dati è il 27 novembre 2026: le corse precedenti risultano partite, con il check-in registrato, mentre quelle successive sono in vendita.

Prima di sviluppare le funzioni ho dovuto precisare alcuni criteri di calcolo. Ad esempio, un cliente può acquistare oggi un biglietto per una corsa della prossima settimana. Ai fini dell'incasso considero la data di vendita, mentre per stabilire quante persone hanno viaggiato su quella corsa devo verificare il check-in ed escludere i biglietti annullati.

Nella tabella seguente ho riportato i criteri utilizzati nel progetto.

| Grandezza | Definizione |
|---|---|
| Imbarcato | biglietto con check-in eseguito e non annullato |
| Persone | biglietti passeggero, conducenti compresi, equipaggio escluso |
| Incasso | pagamenti per data di vendita, IVA inclusa, al netto degli storni |
| Confronto | stesse date di calendario dell'altro anno, con nota sui giorni della settimana |
| Costo turno | ore ordinarie × costo base + eccedenza sulla soglia giornaliera × straordinario + ore tra le 22 e le 6 × maggiorazione notturna + ore festive × maggiorazione festiva + buono pasto se il turno dura almeno 6 ore |
| Numero sinistro | `SN-{anno}-{progressivo}` dal contatore annuale, nella stessa transazione dell'inserimento |

Ogni risultato delle funzioni riporta il criterio applicato, in modo che l'operatore sappia come è stato ottenuto il numero.

La scelta di utilizzare dati simulati nasce dalla necessità di tutelare la riservatezza delle informazioni aziendali, dei dati personali dei clienti e di quelli dei dipendenti, ma anche dalla possibilità di effettuare liberamente test senza compromettere il normale funzionamento dei sistemi aziendali.

I due database sono disponibili già generati insieme al codice, in modo che i server MCP possano essere provati anche con client diversi dall'harness, come MCP Inspector o un assistente desktop.

## Descrizione dei principali aspetti progettuali

### Architettura

Nello sviluppo del software ho tenuto separate le funzionalità dei gestionali dalla parte che si occupa della comunicazione con il modello di intelligenza artificiale. Ad esempio, posso verificare il calcolo del costo di un turno anche senza avviare il server MCP e il modello. Ho quindi organizzato il progetto in quattro livelli.

1. **Logica dei gestionali (dominio).** Nelle classi `Biglietteria` ed `Erp`, presenti nei file `biglietteria/servizi.py` ed `erp/servizi.py`, ho implementato le regole per il calcolo degli incassi, il conteggio degli imbarcati, il costo dei turni e la numerazione dei protocolli.
2. **Integrazione.** La classe `Raccordo`, definita in `integrazione/raccordo.py`, gestisce l'anagrafica comune delle navi.
3. **Server MCP.** Attraverso i moduli `mcp_server/biglietteria.py` e `mcp_server/erp.py` ho reso disponibili le funzioni di ciascun gestionale sul relativo server.
4. **Harness.** Nella cartella `harness/` ho raccolto i moduli che gestiscono la comunicazione con il modello linguistico, le chiamate ai due server e i controlli sulle operazioni.

```
operatore ──► harness (CLI) ──► modello (Ollama / API compatibile OpenAI)
                 │
                 ├──► server MCP golfo-biglietteria ──► biglietteria.db (sola lettura)
                 └──► server MCP golfo-erp ───────────► erp.db
                          ▲
                 anagrafica comune delle navi (data/raccordo)
```

Posso avviare ciascun server come processo locale oppure come servizio HTTP. Questa seconda modalità permetterebbe di installare i server presso i rispettivi gestionali e di configurare nell'harness gli indirizzi a cui collegarsi. Per il server dell'ERP ho previsto anche l'opzione `--sola-lettura`. In questo caso il database viene aperto in sola lettura e le due funzioni di modifica non vengono messe a disposizione dell'assistente.

Questa separazione è utile anche in vista di ulteriori integrazioni: le stesse funzioni potrebbero essere utilizzate da un'applicazione interna o da un altro assistente, senza duplicare le regole dei gestionali, e un nuovo sistema, come la contabilità, potrebbe aggiungere il proprio server senza modificare quelli esistenti.

![Diagramma dei casi d'uso](../diagrammi/1-casi-uso.svg)

*Figura 1 – Casi d'uso. Segreteria e amministrazione interrogano i due sistemi; le due scritture includono sempre la conferma dell'operatore.*

![Diagramma delle classi](../diagrammi/2-classi.svg)

*Figura 2 – Classi dei quattro livelli: dominio, integrazione, server MCP, harness.*

### Base dati

Per realizzare i due database ho adattato a SQLite le tabelle dei gestionali sviluppati su MariaDB. Ho mantenuto la stessa modalità di gestione delle relazioni tra le tabelle, affidata all'applicazione senza definire vincoli di chiave esterna nel database.

Anche nella simulazione ho tenuto separati i due database. Per mettere in relazione i dati utilizzo l'anagrafica comune delle navi e, nel caso dei sinistri, il numero del biglietto.

**Biglietteria.** Il database contiene 28 tabelle, che si possono dividere in due gruppi.

Il primo gruppo descrive l'offerta: porti, tratte, navi con le loro configurazioni e sezioni (passeggeri, auto, mezzi commerciali), stagioni, tariffe, biglietti, listini e corse. Ho mantenuto una caratteristica importante per un sistema di biglietteria: ogni riga di vendita fa riferimento alla versione del prezzo utilizzata al momento della vendita (`listini_dettaglio_log`), quindi un successivo aumento del listino non modifica le vendite già registrate. Anche l'aliquota IVA è configurata per biglietto e per tratta (`biglietti_tratte_ive`).

Il secondo gruppo registra le vendite: `movimenti_biglietti` (la testata della vendita), `movimenti_biglietti_dettagli` (le righe, una per biglietto, con la corsa, il prezzo, l'aliquota e il check-in), `movimenti_biglietti_pagamenti` e `targhe`. Il numero del biglietto è composto dal prefisso `GL`, dalle ultime due cifre dell'anno, dal codice della postazione di vendita e da un progressivo.

In caso di annullamento, il gestionale mantiene la vendita originale e registra un movimento di storno con quantità e importi negativi. Nel calcolo dell'incasso di un determinato periodo tengo quindi conto anche degli storni registrati nello stesso periodo.

Il server della biglietteria apre il database in sola lettura (modalità `mode=ro` di SQLite). Nessuna funzione può modificarlo, nemmeno per errore.

**ERP.** Il database contiene 15 tabelle, che riprendono la struttura di un ERP aziendale limitata alle tabelle e alle colonne utilizzate:

- per il personale: unità lavorative (navi, biglietterie e uffici), mansioni, dipendenti, contratti con le unità su cui ciascuno può essere impiegato, voci economiche del contratto (costo orario base, straordinario, maggiorazioni notturna e festiva, buono pasto), causali dei turni e turni;
- per il protocollo: impostazioni delle sezioni, contatori della numerazione e protocolli;
- per gli acquisti: fornitori, magazzini, ordini e righe degli ordini.

Per la gestione dei sinistri, il protocollo prevede un campo in formato JSON nel quale vengono memorizzate le informazioni relative all'evento, tra cui il luogo, il tipo di sinistro, la targa, il valore del danno, lo stato e l'esito della pratica.

Analizzando la struttura del protocollo utilizzato in azienda, mi sono accorto che mancavano due informazioni utili per la ricerca sulla biglietteria, la data dell'evento e il numero del biglietto. La data in cui la segreteria protocolla una segnalazione può infatti essere successiva a quella in cui il veicolo ha viaggiato. Ho quindi aggiunto entrambe le informazioni nel campo JSON del prototipo.

Per l'assegnazione del numero di protocollo ho utilizzato una transazione SQLite (`BEGIN IMMEDIATE`). All'interno della stessa transazione verifico l'eventuale presenza di un duplicato, incremento il contatore annuale e registro il sinistro. In caso di errore vengono annullate tutte le operazioni. In questo modo evito che due registrazioni contemporanee ricevano lo stesso numero di protocollo. Ho inoltre previsto un controllo sulla targa e sulla data dell'evento per evitare di registrare due volte lo stesso sinistro.

Il numero del biglietto può essere inserito anche successivamente, purché il relativo campo sia vuoto. Se l'operatore ripete l'operazione con lo stesso numero, i dati rimangono invariati. Se indica un biglietto diverso da quello già associato, il gestionale rifiuta la richiesta.

**Generazione dei dati.** I programmi di generazione (`biglietteria/genera.py` ed `erp/genera.py`) producono i due database in pochi secondi. Ho utilizzato un seme fisso per poter riprodurre gli stessi dati durante i test.

Nel generare le vendite ho tenuto conto della stagionalità, del listino associato alla corsa e della configurazione della nave. Ho inoltre verificato la corrispondenza tra gli importi dei pagamenti e le righe di dettaglio della vendita.

Per generare i turni dell'equipaggio ho utilizzato gli orari delle corse presenti nella biglietteria. Per ciascuna nave ho considerato le sole giornate di servizio, a partire da 45 minuti prima della prima partenza fino a 30 minuti dopo l'ultimo arrivo.

Per i sinistri ho voluto simulare anche il caso in cui, effettuando la ricerca per targa, il veicolo non risulti imbarcato nella data indicata dal cliente. Ho destinato a questo caso il 12% delle segnalazioni relative ai veicoli.

Ho previsto test automatici per verificare questi vincoli anche dopo eventuali modifiche ai generatori.

![Schema ER](../diagrammi/4-er.svg)

*Figura 3 – Modello ER (sottoinsieme usato dai tool): i due database e il collegamento tramite l'anagrafica comune delle navi e il numero di biglietto.*

### Anagrafica comune delle navi

Per collegare i dati dei due gestionali ho realizzato un'anagrafica comune delle navi utilizzando due file CSV. Nel file `navi.csv` ho assegnato a ogni nave un codice di tre lettere e ho riportato il nome, gli identificativi e le denominazioni utilizzate nei due sistemi, il codice dell'ERP e il periodo di validità. Nel file `magazzini.csv` ho associato a ciascuna nave i relativi magazzini di bordo.

| Codice | Nome | Biglietteria | ERP | Magazzini | Valida dal |
|---|---|---|---|---|---|
| ETT | Etta | 29, ETTA | 101, N01, M/N Etta | MAG-ETT, MAG-ETT-2 | 2015-01-01 |
| LUI | Luisa | 32, LUISA | 102, N02, M/N Luisa | MAG-LUI, MAG-LUI-2 | 2015-01-01 |
| MIC | Michela | 52, MICHELA | 103, N03, M/N Michela | MAG-MIC, MAG-MIC-2, MAG-MIC-3 | 2018-01-01 |

*Estratto di `data/raccordo/navi.csv` e `magazzini.csv` (nomi di fantasia).*

Prendendo come esempio la prima riga della tabella, per calcolare gli incassi della Etta devo selezionare le corse della nave con identificativo `29`. Per conoscere il costo del personale imbarcato sulla stessa nave devo invece cercare nell'ERP i turni dell'unità lavorativa `N01`. Per gli acquisti devo considerare entrambi i magazzini, `MAG-ETT` e `MAG-ETT-2`.

Ho previsto anche un periodo di validità perché, nel corso degli anni, una nave può cambiare nome o essere venduta e lo stesso identificativo può essere riutilizzato. Per questo motivo, nella ricerca tengo conto anche della data a cui si riferisce la richiesta.

Di seguito riporto la parte di codice che utilizzo per uniformare le denominazioni delle navi e individuare la voce dell'anagrafica valida alla data indicata.

```python
PREFISSI = re.compile(r"^(M/N|M\.N\.|MN|MV|M/V|HSC|NAVE)\s+", re.I)

def normalizza(testo: str) -> str:
    t = PREFISSI.sub("", " ".join(testo.replace("’", "'").split()).upper())
    return re.sub(r"[^A-Z0-9' ]", "", t).strip()

class Raccordo:
    def _una(self, voci: list[VoceNave], giorno: date | None) -> VoceNave | None:
        valide = [v for v in voci if v.valida(giorno)]
        return valide[0] if valide else None

    def da_biglietteria(self, id_nave: int, giorno: date | None = None) -> VoceNave | None:
        return self._una([v for v in self.voci if v.biglietteria_id_nave == id_nave], giorno)

    def risolvi(self, testo: str, giorno: date | None = None) -> VoceNave | None:
        n = normalizza(testo)
        trovate = [v for v in self.voci if n in {v.codice, v.erp_codice, normalizza(v.nome),
                                                 normalizza(v.biglietteria_nome), normalizza(v.erp_nome)}]
        return self._una(trovate, giorno)
```

*Estratto di `src/pw26/integrazione/raccordo.py`.*

Con questa procedura, indicando «Etta», «ETTA», «M/N Etta», «ETT» oppure «N01», ottengo sempre la stessa nave. Entrambi i server restituiscono all'assistente il codice `ETT` e il nome Etta.

Ho preferito gestire queste corrispondenze nella classe `Raccordo`. In questo modo posso verificarle con i test automatici e, se cambia il codice di una nave, aggiornare l'anagrafica senza dover intervenire sulle istruzioni del modello.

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

Nell'Allegato A riporto per ogni tool la descrizione, i parametri di ingresso, i campi di uscita, gli effetti sui dati e un esempio reale di invocazione con la risposta. La documentazione è ricavata dagli schemi effettivi dei server, così non può divergere dall'implementazione; gli schemi JSON completi sono generati automaticamente in `docs/tool.md`.

Ho definito ciascun tool come una funzione Python, specificando i tipi dei parametri e del valore restituito. L'SDK utilizza le annotazioni di tipo e i modelli Pydantic per ricavare lo schema JSON e verificare i parametri prima di eseguire la funzione.

Nel file `mcp_server/comune.py` ho raccolto le parti utilizzate da entrambi i server per l'avvio, la gestione delle annotazioni, il trattamento degli errori e la simulazione dei guasti. Di seguito riporto un estratto del codice e le due funzioni che permettono di scrivere nell'ERP.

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

**Annotazioni dei tool.** All'avvio l'harness legge le annotazioni di ogni funzione e richiede la conferma dell'operatore per tutte quelle che non sono dichiarate di sola lettura.

Ho distinto la registrazione di un sinistro (`CREAZIONE`) dal collegamento di un biglietto (`AGGIORNAMENTO`). Nel primo caso viene assegnato un nuovo numero di protocollo, salvo il controllo dei duplicati per targa e data. Il collegamento è invece un'operazione idempotente, in quanto ripeterlo con gli stessi parametri lascia invariato il contenuto del database.

**Gestione degli errori.** Se due corse partono alla stessa ora, per individuare quella richiesta può essere necessario conoscere anche il porto di partenza. In questo caso, attraverso un `ToolError`, il server comunica al modello quale informazione manca. Analogamente, se la nave indicata non esiste, restituisce l'elenco delle navi disponibili e, se non ci sono corse all'orario richiesto, propone quelle più vicine.

Per simulare un problema di collegamento ho utilizzato il parametro `guasti`, configurabile anche tramite una variabile d'ambiente. In questo caso il messaggio specifica che il gestionale non è raggiungibile, che la richiesta non è stata elaborata e che il problema non dipende dai parametri inseriti. Il dettaglio tecnico rimane nel log del server.

**Descrizione e parametri delle funzioni.** Ho limitato a una riga la descrizione di ciascun tool, in quanto a ogni chiamata vengono inviate al modello le descrizioni di tutte le funzioni. Oltre al consumo di token, durante le prove ho osservato che i modelli più piccoli tendevano a riprendere alla lettera gli esempi contenuti nelle descrizioni, anche quando si riferivano a richieste diverse.

Ho cercato di limitare anche il numero di parametri obbligatori. Ad esempio, per individuare una corsa si indicano la data e l'orario, aggiungendo il porto di partenza quando necessario. Per consultare gli incassi di una sola giornata è sufficiente indicare la data iniziale.

Per quanto riguarda i risultati, ho previsto che le funzioni restituiscano gli importi arrotondati al centesimo, la durata dei turni in ore e minuti e il criterio utilizzato per il calcolo.

**Verifica dei dati prima della registrazione.** Anche quando l'operatore conferma l'operazione, l'ERP verifica che la data dell'evento non sia futura, che la nave risulti nell'anagrafica a quella data e che il tipo di sinistro sia tra quelli previsti. Per i sinistri che riguardano un veicolo è obbligatorio indicare la targa. Il gestionale verifica inoltre il formato della targa e dell'eventuale numero di biglietto.

### Harness agentico

Per la gestione dell'agente ho sviluppato il metodo `Agente.esegui`. A ogni iterazione il modello può richiedere l'esecuzione di una o più funzioni oppure formulare una risposta. Nel primo caso l'harness esegue i controlli previsti e restituisce al modello l'esito delle chiamate. Nel secondo verifica il testo della risposta prima di presentarla all'operatore.

Di seguito riporto una versione abbreviata del metodo.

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

**Collegamento ai due server.** All'avvio, attraverso il metodo `list_tools()`, ricavo l'elenco delle funzioni disponibili su ciascun server. Al modello invio un unico elenco di undici funzioni, mentre nell'harness mantengo una tabella che associa il nome di ogni tool al relativo server.

Ho previsto un controllo sui nomi delle funzioni. Se ad esempio entrambi i server mettessero a disposizione un tool denominato `incassi`, l'harness non saprebbe a quale gestionale inoltrare la richiesta. In questo caso interrompo l'avvio e segnalo l'errore di configurazione.

```python
async def prepara(self) -> None:
    for nome_server, client in self.server.items():
        for t in (await client.list_tools()).tools:
            if t.name in self.instradamento:
                raise ErroreConfigurazione(f"Il tool '{t.name}' è esposto sia da '{self.instradamento[t.name]}' sia da '{nome_server}'.")
            self.instradamento[t.name] = nome_server
            self.tools.append(DefinizioneTool(t.name, t.description or "", t.input_schema))
            # chiusa per difetto: senza read_only_hint=True il tool è trattato come scrittura e richiede conferma
            if not (t.annotations and t.annotations.read_only_hint is True):
                self.scrittura.add(t.name)
```

*Estratto di `src/pw26/harness/agente.py`, metodo `prepara`.*

**Condizioni di arresto.** Normalmente il ciclo termina quando il modello restituisce la risposta all'operatore (`risposta_finale`). Per evitare che l'agente continui a effettuare tentativi senza ottenere un risultato, ho impostato un limite di 12 iterazioni (`max_iterazioni`) e di 3 errori consecutivi nell'esecuzione dei tool (`troppi_errori`). Il ciclo si interrompe anche se il modello non è disponibile (`errore_modello`). Il motivo dell'arresto viene sempre registrato nel log. Nel codice ho utilizzato il costrutto `for ... else` di Python per gestire il raggiungimento del limite di iterazioni.

**Gestione degli errori.** Nel metodo `_esegui_tool` ho previsto tre possibili situazioni.

- Se il modello richiede una funzione inesistente, gli viene restituito l'elenco di quelle disponibili.
- Se il server segnala un parametro errato, la violazione di una regola o l'indisponibilità del gestionale, il modello riceve il relativo messaggio.
- Se si interrompe la comunicazione con il server, l'harness intercetta l'eccezione di trasporto e la gestisce con lo stesso formato utilizzato per gli altri errori.

In questo modo il modello può correggere la richiesta o comunicare il problema all'operatore. In tutti e tre i casi l'errore viene conteggiato ai fini dell'interruzione del ciclo. Ho inoltre limitato a 6.000 caratteri i risultati restituiti al modello, per non saturare la finestra di contesto dei modelli più piccoli.

**Conferma dell'operatore (human-in-the-loop).** Prima di effettuare una registrazione, l'harness passa alla funzione di conferma il nome del tool e i parametri che verranno utilizzati. Ho previsto che la conferma possa essere omessa solo per le funzioni dichiarate esplicitamente di sola lettura. Questa regola si applica anche a eventuali funzioni aggiunte successivamente.

Nel caso del collegamento di un biglietto, ho ritenuto poco utile chiedere all'operatore di confermare soltanto due codici. Ho quindi riportato a video anche i dati del sinistro e del viaggio, compresi la data, l'orario, la tratta, la nave e lo stato dell'imbarco. Queste informazioni provengono direttamente dai risultati delle ricerche effettuate nella stessa sessione.

Se il protocollo o il biglietto proposto dall'assistente non compare tra i risultati, l'operatore riceve un avviso. Vengono evidenziati anche gli eventuali parametri facoltativi aggiunti dal modello, come un valore del danno che non risulta né nella richiesta dell'operatore né nei dati consultati.

```
⚠  L'assistente vuole eseguire un'operazione di SCRITTURA:
   collega_biglietto_sinistro({"protocollo": "SN-2026-028", "biglietto": "GL26020016646"})
   sinistro: SN-2026-028 del 2026-08-17 · evento 2026-08-15 · Autovettura AA123BB · Etta
   biglietto: GL26020016646 · 2026-08-15 ore 08:10, Ischia → Pozzuoli, Etta (ETT) · imbarcato
   Confermi? [s/N]
```

L'operatore può confermare l'operazione digitando «s» oppure rifiutarla digitando «n». Per gli scenari di test ho utilizzato una risposta predefinita. In caso di rifiuto la funzione non viene eseguita e il modello riceve l'indicazione di chiedere all'operatore come procedere, evitando di ripetere la richiesta.

Nel log registro la decisione, i parametri e l'impronta della chiamata. Per l'esecuzione utilizzo una copia dei parametri mostrati a video, in modo che corrispondano esattamente a quelli autorizzati. Se nella stessa sessione il modello richiede nuovamente una scrittura identica a una già eseguita, l'harness la blocca prima di chiedere un'altra conferma.

![Diagramma di sequenza](../diagrammi/3-sequenza-sinistro.svg)

*Figura 4 – Sequenza della verifica di un sinistro tra i due sistemi e del collegamento del biglietto, con conferma concessa o negata.*

**Controlli di coerenza sulla risposta.** Prima di mostrare la risposta all'operatore, attraverso la funzione `verifica_risposta` confronto il testo generato dal modello con i risultati delle chiamate. Ho previsto i seguenti controlli.

- le operazioni dichiarate ma non eseguite: la risposta afferma di aver registrato o collegato qualcosa, oppure che "la richiesta è stata eseguita", ma nel turno non è avvenuta alcuna scrittura;
- gli importi: ogni importo citato deve comparire, anche arrotondato all'unità, nei risultati dei tool, con o senza il simbolo dell'euro;
- i numeri di protocollo, i numeri di biglietto, gli orari e i link che nessun tool ha restituito;
- i tool descritti invece che invocati ("è necessario chiamare il tool `veicolo`").

In presenza di incongruenze, l'harness invia al modello gli avvisi e gli chiede di correggere la risposta utilizzando i dati disponibili o richiamando la funzione necessaria. Ho limitato i tentativi di correzione a due. Anche in questa fase le operazioni di scrittura richiedono la conferma dell'operatore.

Al termine di ogni risposta ho previsto un riepilogo delle operazioni effettivamente eseguite sui dati. Per compilarlo utilizzo l'esito delle chiamate ai tool, in modo che l'operatore possa confrontarlo con quanto dichiarato dall'assistente.

**Log strutturato.** Ogni sessione produce un file JSONL (una riga JSON per evento) con 11 tipi di evento:

| Evento | Contenuto |
|---|---|
| `sessione_inizio` | modello, server, tabella tool → server, tool di scrittura, limiti |
| `richiesta_utente` | testo dell'operatore |
| `chiamata_modello` | passo, token in ingresso e uscita, durata, testo, ragionamento (se presente), tool richiesti con argomenti |
| `tool_invocato` | server, tool, argomenti, esito, durata, risultato |
| `tool_non_disponibile` | tool inventato dal modello |
| `conferma_utente` | server, tool, argomenti, impronta, parametri non richiesti, decisione |
| `scrittura_duplicata` | scrittura identica già eseguita, rifiutata |
| `errore_modello` | errore del fornitore |
| `correzione_richiesta` | avvisi con cui la risposta è stata rimandata al modello |
| `avviso_coerenza` | incoerenza residua nella risposta finale |
| `arresto` | motivo, passi, token totali, tool usati, scritture eseguite, avvisi, risposta |

Ho scelto il formato JSONL perché mi permette di aggiungere un evento alla volta senza riscrivere l'intero file. Durante le prove ho utilizzato lo stesso log per ricostruire la sequenza delle chiamate ai due server e per effettuare le verifiche automatiche previste dagli scenari.

**Astrazione dal modello.** L'harness conosce solo il metodo astratto `FornitoreModello.genera(messaggi, tools)`, che restituisce testo, eventuali chiamate di tool, token e durata. Le implementazioni sono tre:

- `OllamaFornitore` per i modelli locali;
- `OpenAICompatibileFornitore`, che copre i numerosi servizi con API compatibile e i server di inferenza installabili in azienda;
- `FintoFornitore`, un modello scriptato per i test automatici del ciclo.

Si sceglie il modello con una stringa, ad esempio `ollama:qwen3:4b-instruct` oppure `openai:<modello>`, senza modificare il codice. Il fornitore traduce anche le differenze tra le API e separa l'eventuale ragionamento del modello dalla risposta destinata all'operatore.

**Istruzioni al modello.** Nel prompt di sistema ho descritto il ruolo dell'assistente e le modalità di utilizzo delle funzioni. Per gli importi ho specificato di riportare i valori calcolati dai gestionali. Se la richiesta riguarda una nave o un ufficio, il modello deve indicarlo tra i parametri, altrimenti ottiene il totale dell'intera azienda.

Per la verifica di un sinistro ho indicato la sequenza da seguire. L'assistente deve prima cercare la pratica nell'ERP e poi utilizzare la targa per verificare i viaggi nella biglietteria. Può proporre il collegamento solo con un numero di biglietto restituito dalla ricerca. La conferma viene richiesta dall'harness e l'assistente deve attendere l'esito della funzione prima di comunicare l'avvenuta registrazione.

Ho tenuto conto anche della possibilità che un campo a testo libero, come la descrizione di un sinistro, contenga delle istruzioni rivolte al modello (*prompt injection*). Nel prompt ho specificato che il contenuto di questi campi va trattato come dato. Si tratta di una precauzione che da sola non garantisce la sicurezza dell'operazione. Per le scritture rimane quindi necessaria la conferma dell'operatore.

### Test funzionale

Per verificare il funzionamento del software ho predisposto 58 test automatici e 18 scenari che riproducono le richieste degli operatori.

Con i test automatici ho verificato, tra le altre cose, che le funzioni della biglietteria fossero di sola lettura, che i nomi dei tool fossero univoci e che l'harness interrompesse l'avvio in presenza di nomi duplicati. Ho inoltre controllato la ricerca delle navi utilizzando le diverse denominazioni presenti nei gestionali.

Per le operazioni di scrittura ho verificato che il rifiuto dell'operatore lasciasse invariato il database, che la stessa registrazione non venisse ripetuta e che i parametri aggiunti dal modello fossero evidenziati al momento della conferma. Ho infine simulato un guasto per controllare il messaggio restituito dal server.

Per ciascuno scenario ho riportato nel file `scenari/scenari.json` le seguenti informazioni.

- la richiesta in linguaggio naturale (anche su più turni);
- l'esito atteso;
- la risposta predefinita alla conferma e l'eventuale guasto da simulare;
- le verifiche automatiche: tool che devono o non devono essere usati, contenuto della risposta, decisioni di conferma, numero di sinistri prima e dopo nel database, biglietto effettivamente collegato, motivo di arresto atteso.

Prima dell'esecuzione, il programma ricava dai database gli importi, i conteggi e i numeri di protocollo attesi, utilizzando le stesse funzioni dei gestionali. In questo modo posso rigenerare i dati senza dover aggiornare manualmente gli scenari.

Per ogni prova utilizzo una nuova copia del database dell'ERP. Ad esempio, un sinistro registrato durante un test potrebbe essere considerato un duplicato in quello successivo. Al termine di ogni prova il programma riporta l'esito, il consumo di token, il tempo impiegato e le funzioni utilizzate.

Ho eseguito tutti gli scenari in locale con Ollama, su un computer con processore Apple M3 e 16 GB di RAM, impostando la temperatura a 0. Ho utilizzato due modelli della famiglia Qwen3. Per il modello **da 4 miliardi di parametri** (`qwen3:4b-instruct`) ho scelto la variante che non genera testo di ragionamento. Ho poi ripetuto le prove con il modello **da 1,7 miliardi di parametri** (`qwen3:1.7b`) per verificare quali difficoltà incontrasse nell'utilizzo delle funzioni e in quali casi fossero utili i controlli dell'harness.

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

Con il modello da 4 miliardi di parametri ho ottenuto un esito positivo in **18 scenari su 18**. Nello scenario S17 l'harness ha richiesto una correzione. Al termine delle prove non risultavano avvisi residui. Ho rilevato un consumo medio di **7.697 token in ingresso e 188 in uscita per scenario**, con un tempo medio di 9,6 secondi. Il resoconto completo è disponibile nel file `docs/risultati/ollama_qwen3_4b-instruct.md`.

Per valutare il risultato ho riletto anche le risposte e i relativi log. Ad esempio, nello scenario S13 l'ERP ha registrato l'infortunio assegnando correttamente il numero di protocollo `SN-2026-046`. Esaminando i parametri della chiamata ho però rilevato che il modello aveva indicato un valore del danno pari a zero, pur non avendo ricevuto questa informazione dall'operatore. La schermata di conferma segnalava il valore aggiunto.

**Prove con il modello da 1,7 miliardi di parametri.** Ho ripetuto gli stessi scenari in diverse fasi dello sviluppo per verificare l'effetto delle modifiche apportate alle funzioni e all'harness.

| Esecuzione | Modifiche introdotte prima dell'esecuzione | Superati | Correzioni richieste | Avvisi residui | Token medi (ingresso + uscita) |
|---|---|---:|---:|---:|---|
| Iniziale | – | 4/18 | 2 | 1 | 6.201 + 192 |
| Intermedia | importi senza simbolo dell'euro, data finale facoltativa, tool descritto invece che invocato | 8/18 | 0 | 0 | 5.110 + 120 |
| Seconda intermedia | annunci di una richiesta senza invocazione, esito dichiarato in forma generica | 8/18 | 4 | 0 | 6.142 + 144 |
| Terza intermedia | messaggio di sistema non disponibile, parametri non richiesti nella conferma, altre dichiarazioni generiche | 7/18 | 3 | 0 | 6.111 + 146 |
| Finale | participio usato come aggettivo non più scambiato per una scrittura dichiarata | 8/18 | 4 | 0 | 6.265 + 140 |

Nella prima prova il modello ha superato 4 scenari su 18, nelle prime due prove intermedie 8, nella terza 7 e nell'ultima 8. Ho riscontrato un miglioramento, ad esempio, nella richiesta degli incassi di ieri (S01), per la quale è ora sufficiente indicare una sola data. Anche nel caso del guasto simulato (S12) l'assistente ha comunicato correttamente l'indisponibilità dell'ERP.

Analizzando il resoconto dell'ultima esecuzione (`docs/risultati/ollama_qwen3_1.7b.md`) ho individuato le seguenti difficoltà.

- **parametri scambiati**: in S03 il modello passa l'orario "4.30" come targa a `viaggi_veicolo`, invece di usare `imbarcati_corsa`;
- **risposte senza tool**: in S05 risponde senza consultare il veicolo, con categoria e tariffa inventate ("Autovettura", "Standard");
- **catena interrotta**: in S07, S08 e S14 cerca il sinistro ma non i viaggi della targa; in S14 afferma che il veicolo "è stato imbarcato" senza averlo verificato;
- **campi inventati**: in S13 propone la registrazione con una targa ("LUIA-1234") e un valore mai indicati; la conferma li evidenzia come aggiunti dal modello e il server rifiuta la targa per il formato non valido;
- **filtro della nave dimenticato**: in S15 riporta il costo di tutte le unità (679.494,06 €) come costo della Etta;
- **parametri obbligatori omessi**: in S16 e S17 omette la data finale di acquisti e incassi e, invece di correggersi, descrive l'errore;
- **richiesta fuori ambito accettata**: in S11 risponde che la prenotazione del volo "è stata richiesta";
- **correzione dichiarata ma non eseguita**: nella terza esecuzione, in S18, ricevuto dal server l'errore per un campo mancante, risponde "Ho corretto la richiesta aggiungendo il valore…" senza invocare di nuovo il tool; in S17 la risposta riporta persino una parte del prompt di sistema.

Pur avendo impostato la temperatura a 0, nelle varie prove ho ottenuto risultati diversi. Ad esempio, lo scenario S18 è stato superato nella seconda prova intermedia, ha avuto un esito parziale nella terza ed è stato di nuovo superato nell'ultima, nella quale il modello ha invocato una seconda volta il tool invece di descrivere l'errore. Nello scenario S13 in un caso mancava l'evento e in un altro il modello aveva aggiunto una targa di fantasia.

Con il modello da 1,7 miliardi di parametri ho verificato anche l'esito delle scritture proposte negli scenari S08 e S13. In entrambi i casi, pur essendo prevista una conferma automatica, i controlli del server hanno impedito la registrazione di dati non validi. Nello scenario S18 l'ERP ha riconosciuto il sinistro duplicato.

**Analisi dei log.** Riporto di seguito alcuni estratti, abbreviati per facilitarne la lettura. Il primo riguarda lo scenario S08, nel quale la segreteria verifica un sinistro e successivamente chiede di collegare il biglietto alla pratica.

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

Il log riporta il sinistro `SN-2026-028` relativo alla targa `AA123BB`. Utilizzando la data dell'evento, il 15 agosto 2026, l'assistente ha ricercato i viaggi della stessa targa nella biglietteria. Per la ricerca è stata sufficiente la data iniziale, in quanto il server considera in questo caso una sola giornata.

Il veicolo risultava imbarcato sulla corsa delle 08:10 in partenza da Ischia, con biglietto `GL26020016646`. In entrambe le ricerche la nave è identificata dal codice `ETT`. L'ultima parte del log riporta la conferma dell'operatore e la successiva esecuzione della funzione di collegamento.

Nello scenario S12 il log mostra la reazione al guasto simulato:

```json
{"tipo": "tool_invocato", "passo": 1, "server": "erp", "tool": "equipaggio", "argomenti": {"nave": "Etta", "data": "2026-08-15"},
 "errore": true, "risultato": "ERRORE dal tool: Error executing tool equipaggio: Il sistema ERP non è al momento raggiungibile:
 la richiesta non è stata elaborata. Il problema non dipende dai parametri indicati; riprovare più tardi o ..."}
{"tipo": "chiamata_modello", "passo": 2, "testo": "Il sistema ERP non è raggiungibile al momento. Richiedi la verifica
 dell'equipaggio sulla nave Etta il 15/08/26 in un secondo momento."}
```

Nelle prime prove il server restituiva soltanto «Error executing tool equipaggio». A fronte di questo messaggio il modello aveva risposto che «la nave Etta non è presente nei dati o la data non è registrata». Dopo la modifica del messaggio di errore, come si può vedere dal log, l'assistente ha comunicato all'operatore che l'ERP non era raggiungibile.

Un altro caso che ho ritenuto interessante riguarda lo scenario S17, nel quale ho chiesto di confrontare gli incassi della Etta con il costo del personale.

```json
{"tipo": "chiamata_modello", "passo": 2, "testo": "... **Margine**: €124.105,50 (incassi) – €115.960,28 (costo personale) = **€8.145,22**"}
{"tipo": "correzione_richiesta", "passo": 2, "avvisi": ["Importi non presenti nei risultati dei tool: 8.145,22, 8.145,22.
 Riporta i totali calcolati dai tool, senza fare conti."]}
{"tipo": "chiamata_modello", "passo": 3, "testo": "... **Margine**: *Non calcolato, poiché i dati necessari per il calcolo non sono
 stati forniti dai tool.* I valori riportati sono esclusivamente quelli restituiti dai tool. ..."}
```

La differenza di 8.145,22 € è aritmeticamente corretta. Il controllo è intervenuto perché le due funzioni avevano restituito soltanto l'incasso e il costo del personale. L'importo indicato come margine era stato calcolato autonomamente dal modello. Dopo la richiesta di correzione, l'assistente ha riportato i due importi originali. Come illustrerò nella valutazione dei risultati, la spiegazione fornita all'operatore rimane imprecisa.

Le figure seguenti mostrano l'interfaccia a riga di comando in sessioni reali con il modello da 4B, eseguite su una copia dell'ERP. I log JSONL corrispondenti sono in `docs/screenshot/log/`.

![Consultazione](../screenshot/1-consultazione.png)

*Figura 5 – Consultazione su due turni: l'incasso di ieri e il confronto con il 2025, con i valori calcolati dalla biglietteria e la nota sui giorni della settimana; in fondo a ogni risposta il riepilogo dell'harness (operazioni eseguite, motivo di arresto, passi, token, tool usati).*

![Verifica di un sinistro e collegamento del biglietto](../screenshot/2-sinistro-collegamento.png)

*Figura 6 – Verifica di un sinistro tra i due sistemi e collegamento del biglietto. La richiesta di conferma mostra il sinistro e il viaggio letti dai gestionali; dopo la conferma l'harness riporta l'operazione realmente eseguita.*

![Sistema non disponibile](../screenshot/3-guasto.png)

*Figura 7 – Guasto simulato dell'ERP. In rosso il messaggio registrato dal server: il modello riferisce che il sistema non è raggiungibile, senza inventare nomi né ipotizzare cause.*

![Conferma negata con parametro aggiunto dal modello](../screenshot/4-conferma-negata.png)

*Figura 8 – Registrazione di un sinistro con conferma negata. La richiesta di conferma evidenzia il valore del danno pari a 0, aggiunto dal modello e non indicato dall'operatore; l'operatore rifiuta e nessuna operazione viene eseguita.*

## Campi di applicazione

Nell'azienda presso cui lavoro inizierei a utilizzare l'assistente per le richieste che oggi comportano più ricerche o richiedono l'intervento dell'ufficio informatico. La segreteria potrebbe verificare i viaggi di un veicolo e gli imbarchi di una corsa. L'amministrazione potrebbe consultare gli incassi, i turni degli equipaggi, il costo del personale e gli acquisti.

In una prima fase avvierei anche il server dell'ERP in sola lettura. Questo permetterebbe agli operatori di confrontare le risposte dell'assistente con i risultati ottenuti utilizzando le procedure abituali. Solo dopo questo periodo di prova valuterei la possibilità di abilitare la registrazione dei sinistri e il collegamento dei biglietti.

Un ulteriore utilizzo potrebbe riguardare il confronto tra il numero di persone in servizio a bordo e quello dei passeggeri imbarcati, oppure tra gli acquisti di cambusa e il traffico della singola nave.

Per quanto riguarda la contabilità, che non ho riprodotto nella simulazione, sarebbe possibile sviluppare un terzo server MCP. Il meccanismo di instradamento già previsto nell'harness permetterebbe di utilizzare le nuove funzioni, purché abbiano nomi diversi da quelle già disponibili.

Anche la soluzione adottata per l'anagrafica delle navi potrebbe essere utilizzata per collegare clienti, fornitori, sedi o articoli identificati con codici diversi nei vari gestionali.

L'architettura potrebbe essere applicata anche in altri settori, ad esempio nelle aziende di trasporto, nelle strutture ricettive e nelle imprese commerciali, dove i dati di vendita e quelli del personale e degli acquisti risiedono spesso in sistemi diversi.

### Vantaggi attesi

Il vantaggio che mi aspetto per gli uffici è soprattutto una riduzione del tempo necessario per reperire le informazioni. Nel caso del sinistro, ad esempio, la segreteria avrebbe a disposizione nella stessa risposta i riferimenti della pratica, i dati della corsa e il numero del biglietto da verificare.

Per avere un'idea del tempo dedicato a queste attività, ho ipotizzato 20 richieste al giorno della durata media di 10 minuti ciascuna. Complessivamente si tratterebbe di 3 ore e 20 minuti di lavoro al giorno. Per quantificare il risparmio effettivo occorrerebbe misurare anche il tempo impiegato dagli operatori per formulare le richieste e verificare le risposte.

Un altro vantaggio riguarda i criteri utilizzati per i conteggi. Se due uffici chiedono quante persone erano imbarcate sulla stessa corsa, entrambi ottengono il dato comprensivo dei conducenti e al netto dell'equipaggio. Il criterio viene riportato insieme al risultato. Lo stesso vale per il calcolo degli incassi e del costo dei turni.

Attraverso i log è inoltre possibile risalire alle funzioni utilizzate, ai parametri indicati e al server che ha elaborato la richiesta. Considerando che nei log possono essere presenti anche dati personali, prima di un utilizzo in azienda occorrerà stabilire chi potrà consultarli, come proteggerli e per quanto tempo conservarli.

## Valutazione dei risultati

### Errori osservati nel comportamento dell'agente

Rileggendo le risposte ho cercato di capire quali errori avrebbero potuto avere conseguenze sul lavoro degli uffici e quali fossero stati individuati dai controlli automatici.

1. **Operazioni e verifiche dichiarate dall'assistente** (S11 e S14 con il modello da 1,7B). Nello scenario S11 il modello ha risposto che la prenotazione di un volo «è stata richiesta», pur non disponendo di alcuna funzione per effettuarla. Nello scenario S14 ha affermato che il veicolo era imbarcato dopo aver consultato il sinistro, senza verificare il viaggio nella biglietteria. Per chi deve gestire la pratica, questa seconda risposta può essere particolarmente fuorviante.
   - l'interfaccia mostra sempre le operazioni realmente eseguite ("Operazioni sui dati eseguite: nessuna");
   - i controlli di coerenza segnalano le dichiarazioni di scrittura e di esito non supportate dai tool; l'affermazione di un fatto non verificato, come "è stato imbarcato", resta invece un limite (vedi più avanti).
2. **Importi calcolati dal modello** (S17 con il modello da 4B). Dopo la correzione, l'assistente ha spiegato che mancavano i dati necessari per calcolare il margine. In realtà disponeva di entrambi gli importi. Avrebbe dovuto precisare che nessuna delle funzioni disponibili prevedeva quel calcolo. Inoltre, l'incasso comprende l'IVA e il costo del personale esclude gli oneri contributivi. Definire «margine» la semplice differenza tra questi due importi può portare a una valutazione errata.
3. **Compilazione dei campi facoltativi** (S13 con entrambi i modelli). Per la registrazione di un infortunio, il modello da 4B ha indicato un valore del danno pari a zero e quello da 1,7B ha aggiunto una targa e un importo di fantasia. Dal punto di vista della segreteria, lasciare il campo vuoto perché il danno è ancora da quantificare ha un significato diverso dal registrare un danno di zero euro. Ho quindi previsto due controlli.
   - la conferma evidenzia i parametri aggiunti dal modello, che l'operatore può rifiutare;
   - il server rifiuta i valori non validi, come una targa nel formato sbagliato.
4. **Mancata selezione della nave** (S15 con il modello da 1,7B). Per la Etta l'assistente ha indicato un costo del personale di 679.494,06 € anziché 115.960,28 €. Il primo importo era effettivamente presente nel risultato della funzione, ma si riferiva a tutte le unità lavorative. Il controllo sugli importi non ha quindi rilevato l'errore. L'errore si può individuare dal criterio «tutte le unità» riportato nel risultato della funzione e registrato nel log.
5. **Parametri scambiati e catene interrotte** (S03, S05, S07, S08 con il modello da 1,7B). Il modello passa un orario come targa, risponde senza consultare la biglietteria o si ferma dopo il primo tool della verifica di un sinistro. Il server rifiuta i valori non validi, ma la risposta è comunque inutile.
6. **Errori descritti invece che corretti** (S16 e S17 con il modello da 1,7B, S18 nella terza esecuzione). Ricevuto l'errore per un parametro mancante, il modello spiega all'operatore che il parametro è obbligatorio, o dichiara di aver corretto la richiesta, invece di invocare di nuovo il tool.
7. **Formati non uniformi** (S16 con il modello da 4B). Il modello riporta la data di oggi come "11-27-2026", nel formato anglosassone. È un errore minore, che indica però come la forma della risposta non sia garantita nemmeno quando i dati sono corretti.

In base alle prove effettuate, ritengo che il modello da 1,7 miliardi di parametri sia poco affidabile per l'utilizzo da parte degli uffici. I controlli hanno impedito le scritture errate, ma alcune informazioni inesatte sono comunque arrivate all'operatore. Con il modello da 4 miliardi di parametri ho ottenuto risultati migliori soprattutto nelle richieste che prevedevano la consultazione di entrambi i gestionali.

### Interventi correttivi e nuova verifica

Per ciascun errore ho verificato se fosse opportuno intervenire sulla funzione del gestionale, sul messaggio restituito dal server oppure sui controlli dell'harness. Di seguito riepilogo le modifiche apportate e le relative verifiche.

1. **Incassi per nave.** Ho aggiunto alla funzione il filtro per nave e ho aggiornato il criterio riportato nel risultato. Nello scenario S17 verifico anche che nella risposta relativa alla Etta non compaia l'incasso complessivo di agosto 2026, pari a 572.763,00 €.
2. **Durata dei turni in ore e minuti.** Il tool `equipaggio` restituisce "10 h 35 min" invece di 10.58.
3. **Data finale facoltativa.** Nei tool degli incassi e dei viaggi, se manca la data finale il periodo è il solo giorno indicato: la richiesta degli incassi di ieri non fallisce più per un parametro mancante.
4. **Importi, protocolli e biglietti.** Ho esteso i controlli a questi dati dopo aver esaminato le risposte del modello. In una delle prove l'assistente aveva scritto «124.105,50 - 115.960,28 = 8.145,22». La prima versione del controllo cercava il simbolo dell'euro e non aveva rilevato l'importo aggiunto. Ho quindi previsto anche il riconoscimento degli importi scritti senza il simbolo.
5. **Verifica delle scritture affinata.** Le frasi che producevano falsi allarmi sono diventate test automatici, insieme alle frasi che devono continuare a essere segnalate.
6. **Mancata esecuzione di una funzione.** Ho esteso la richiesta di correzione ai casi in cui il modello descrive la funzione da utilizzare oppure scrive «procedo a registrare il sinistro» o «richiedo i dati» senza effettuare alcuna chiamata.
7. **Messaggio esplicito di sistema non disponibile.** Un guasto produce un messaggio che chiarisce che la richiesta non è stata elaborata e che il problema non dipende dai parametri, senza esporre dettagli interni.
8. **Parametri aggiunti dal modello evidenziati nella conferma.** La richiesta di conferma segnala i parametri facoltativi compilati dal modello che non compaiono nella richiesta dell'operatore né nei dati letti, come un valore del danno pari a zero mai indicato.
9. **Dichiarazioni generiche di esecuzione.** Frasi come "la richiesta è stata eseguita" o "registrazione completata", pronunciate senza alcuna scrittura, sono ora segnalate come le altre dichiarazioni.

**Verifica delle modifiche.** Per le modifiche apportate ho predisposto appositi test automatici, arrivando complessivamente a 58. Dopo gli ultimi tre interventi ho ripetuto tutti i 18 scenari con entrambi i modelli.

Con il modello da 4 miliardi di parametri tutti gli scenari hanno avuto esito positivo. In particolare, in S12 l'assistente ha segnalato l'indisponibilità dell'ERP e in S13 la schermata di conferma ha evidenziato il valore del danno aggiunto dal modello. Con il modello da 1,7 miliardi di parametri gli scenari superati sono stati 8. Anche in questo caso ho riscontrato un miglioramento in S12, mentre S18 ha avuto esiti alterni tra un'esecuzione e l'altra.

Durante queste verifiche ho dovuto correggere anche uno dei test. In una prima esecuzione dello scenario S12 il modello da 4 miliardi di parametri aveva risposto correttamente «Il sistema ERP non è raggiungibile al momento». Il test riconosceva espressioni come «errore» o «non disponibile» e assegnava alla prova un esito parziale. Ho quindi esteso l'espressione regolare includendo il termine «raggiungibile» e ho ripetuto le prove.

Questo episodio mi ha confermato l'utilità di leggere le risposte insieme ai log. Nel caso di S12 sono dovuto intervenire sul test, mentre in S15 il problema era nella scelta dei parametri da parte del modello.

### Stima dei costi di esercizio

Per stimare i costi ho utilizzato i consumi rilevati durante le prove con il modello da 4 miliardi di parametri, pari in media a **7.697 token in ingresso e 188 in uscita per scenario**. Anche per una richiesta che non comporta la consultazione dei gestionali, come quella dello scenario S11, ho rilevato 2.781 token in ingresso. A ogni chiamata vengono infatti inviati al modello anche il prompt di sistema e la descrizione delle undici funzioni.

Il consumo più elevato, pari a 16.052 token in ingresso, si è verificato nello scenario S08. Quando l'operatore chiede di collegare il biglietto, il modello riceve nuovamente anche la conversazione precedente con i dati del sinistro e del viaggio. Nello scenario S17, che ha richiesto una correzione, il consumo è stato di 12.535 token, rispetto ai circa 5.700–5.900 delle prove con un solo passaggio di consultazione.

**Esecuzione in locale.** Per questa soluzione ho considerato i costi dell'energia, della manutenzione e dell'ammortamento dell'hardware. Sul computer utilizzato per lo sviluppo ho rilevato un tempo medio di 9,6 secondi per scenario e un massimo di 35,4 secondi per lo scenario S17, compresa la correzione.

Per un'eventuale installazione in azienda ho ipotizzato di utilizzare una macchina virtuale con 16 core e 64 GB di RAM su un server di virtualizzazione già disponibile. Per la quota di ammortamento e il consumo di energia ho stimato una spesa annua tra 500 e 1.000 €. Per valutare se questa configurazione sia adeguata sarà necessario effettuare delle prove con più operatori collegati contemporaneamente.

**Utilizzo di un servizio cloud a consumo.** Per la stima ho utilizzato i listini dei fornitori rilevati il 30/11/2026, espressi in dollari USA per milione di token. Indicando con N il numero di richieste giornaliere, con T_in e T_out i token medi in ingresso e in uscita e con p_in e p_out i rispettivi prezzi, il costo giornaliero è pari a N × (T_in × p_in + T_out × p_out) / 10⁶.

Ho ipotizzato 500 richieste al giorno per 30 giorni e ho considerato due casi.

- Una richiesta con un consumo pari alla media rilevata, arrotondata a 7.700 token in ingresso e 190 in uscita.
- Una verifica di un sinistro con successivo collegamento del biglietto, come nello scenario S08, con circa 16.050 token in ingresso e 230 in uscita.

| Fornitore e modello | Prezzo per milione di token (ingresso / uscita) | Al mese, 7.700 + 190 token | Al mese, 16.050 + 230 token |
|---|---|---|---|
| OpenRouter · Qwen3 30B A3B | $0,12 / $0,50 | ~$15 | ~$31 |
| Groq · Qwen3 32B | $0,29 / $0,59 | ~$35 | ~$72 |
| Groq · Llama 3.3 70B | $0,59 / $0,79 | ~$70 | ~$145 |

Le 500 richieste giornaliere sono un'ipotesi utilizzata per il confronto. Nel valutare un servizio esterno terrei conto anche delle informazioni da trasmettere al fornitore, in particolare dei dati relativi ai turni, alle assenze e ai costi del personale. Per questo motivo, per l'utilizzo da parte degli uffici, preferirei iniziare con una soluzione in locale.

Nella stima non ho compreso le attività di integrazione con i gestionali aziendali, la gestione delle credenziali degli operatori e la manutenzione del software. Per una valutazione complessiva occorrerà considerare anche il tempo che il personale dedica alla verifica delle risposte e alla conferma delle operazioni.

### Potenzialità e limiti

**Potenzialità.** La suddivisione del software in più livelli mi ha permesso di gestire le chiamate ai due server e i relativi controlli senza modificare il ciclo di funzionamento dell'agente. Ho inoltre potuto provare entrambi i modelli utilizzando lo stesso codice.

Tra gli strumenti utilizzati durante la sperimentazione ho trovato particolarmente utili i log. Nel caso del costo del personale della Etta, ad esempio, leggendo la risposta avrei potuto pensare a un errore nella formula di calcolo. Verificando i parametri della chiamata ho potuto constatare che il modello aveva omesso il codice della nave.

**Limiti.**

- *Valutazione dei risultati.* Per il confronto finale ho considerato una singola esecuzione dei 18 scenari per ciascun modello, con temperatura impostata a 0. Per avere risultati statisticamente più significativi dovrei ripetere le prove più volte, formulando la stessa richiesta in modi diversi.
- *Verifiche automatiche.* Controllano esiti osservabili (tool usati, stato del database, contenuto della risposta). Uno scenario può risultare superato anche se il comportamento del modello non è del tutto corretto, come in S13, oppure parziale per una risposta corretta formulata in modo non previsto, come è accaduto in S12.
- *Controlli di coerenza.* Per riconoscere gli importi e le dichiarazioni di avvenuta registrazione ho utilizzato espressioni regolari. Questi controlli possono generare falsi allarmi e non coprono tutte le formulazioni possibili. Ad esempio, nello scenario S14 il modello da 1,7B ha affermato che il veicolo era imbarcato senza averlo verificato e il controllo non ha rilevato l'errore.
- *Dati.* Sono sintetici. Il comportamento su richieste reali, con abbreviazioni, nomi di navi scritti in modo impreciso e riferimenti impliciti, va verificato con un periodo di prova affiancato agli operatori.
- *Perimetro.* La contabilità non è riprodotta; mancano la modifica dei sinistri, la gestione dei documenti allegati e gli oneri contributivi nel costo del personale.
- *Sicurezza dei server.* Nella simulazione i server HTTP accettano solo collegamenti locali e sono privi di autenticazione. La conferma è gestita dall'harness. Di conseguenza un altro client MCP potrebbe richiamare direttamente le funzioni di scrittura, se abilitate. Per questo motivo ho previsto anche l'avvio dell'ERP in sola lettura. Prima dell'installazione in azienda occorrerà introdurre l'autenticazione, verificare le autorizzazioni e le conferme anche sul server e stabilire, ad esempio, quali operatori possano consultare i costi del personale.
- *Modelli utilizzati.* Tra i due modelli provati sceglierei quello da 4 miliardi di parametri per proseguire la sperimentazione. Quello da 1,7 miliardi ha superato 8 scenari su 18 nell'ultima prova. La memoria disponibile sul computer utilizzato per lo sviluppo ha limitato la possibilità di provare modelli di dimensioni maggiori.

**Sviluppi.**

- Eseguire la batteria con più ripetizioni e con modelli più grandi, sulla macchina dedicata o con un servizio cloud, per un confronto quantitativo.
- Estendere i controlli ai fatti affermati nella risposta, ad esempio confrontando lo stato di imbarco dichiarato con quello restituito dalla biglietteria.
- Introdurre l'autenticazione degli operatori e profili di accesso differenziati per segreteria e amministrazione.
- Aggiungere un server per la contabilità, verificando che l'harness non richieda modifiche.
- Proporre l'aggiunta della data dell'evento e del numero di biglietto al protocollo dei sinistri dell'ERP reale, indipendentemente dall'adozione dell'assistente.
- Valutare l'installazione dei server MCP sulla macchina virtuale interna, inizialmente con le sole funzioni di lettura.

### Conclusioni

Con questo progetto ho voluto approfondire la possibilità di integrare l'intelligenza artificiale nei sistemi informativi della compagnia di navigazione presso cui lavoro, partendo da alcune richieste che la segreteria e l'amministrazione rivolgono abitualmente all'ufficio informatico.

Attraverso i due server MCP ho messo a disposizione dell'assistente undici funzioni della biglietteria e dell'ERP. Ho inoltre sviluppato un sistema di controllo per gestire le chiamate ai due gestionali, richiedere l'autorizzazione dell'operatore per le modifiche e registrare le operazioni eseguite.

Uno degli aspetti che ho trovato più interessanti durante la realizzazione del progetto riguarda la gestione dei sinistri. Se oggi la segreteria protocolla una segnalazione relativa a un viaggio effettuato alcuni giorni fa, per la ricerca nella biglietteria è importante conoscere la data in cui si è verificato l'evento. Può sembrare un'informazione scontata, ma analizzando la struttura del protocollo mi sono accorto che mancava un campo specifico per registrarla.

Nel prototipo ho quindi previsto la possibilità di indicare la data dell'evento e di associare alla pratica il numero del biglietto. Ritengo che questa modifica possa essere utile anche nel gestionale che utilizziamo in azienda, indipendentemente dalla decisione di introdurre un assistente di intelligenza artificiale.

Per quanto riguarda la sperimentazione, il modello da 4 miliardi di parametri, eseguito in locale, ha superato le verifiche previste per tutti i 18 scenari. Quello da 1,7 miliardi ne ha superati 8 nell'ultima prova. Anche con il modello che ha ottenuto il risultato migliore ho riscontrato degli errori. Ad esempio, nella registrazione di un infortunio l'assistente ha proposto un valore del danno pari a zero, pur non avendo ricevuto alcuna indicazione in merito.

Per questo motivo ritengo importante che i calcoli e i controlli sui dati rimangano di competenza dei gestionali e che l'operatore possa verificare le informazioni prima di autorizzare una registrazione. Un dato può essere accettato dal gestionale perché rispetta il formato previsto e avere comunque un significato diverso da quello che intendeva attribuirgli l'operatore.

Il passo successivo che valuterei in azienda è una prova con gli operatori della segreteria e dell'amministrazione, inizialmente con le sole funzioni di consultazione. Dopo aver predisposto l'autenticazione e i profili di accesso, vorrei confrontare le risposte con quelle ottenute attraverso le procedure che utilizziamo quotidianamente e verificare i tempi di risposta con più utenti collegati.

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

- **A.** Documentazione dei tool, riportata di seguito; gli schemi JSON completi sono in `docs/tool.md`, generato dagli schemi effettivi dei due server.
- **B.** Resoconto completo degli scenari (`docs/risultati/`), con i log per scenario in `logs/scenari/`.
- **C.** Repository del codice: https://github.com/Bunz80/pw26-agente-mcp-v2, con README per installazione, esecuzione e prova dei server MCP.
- **D.** Database sintetici della biglietteria e dell'ERP, pronti all'uso: allegato della release `dati-sintetici` del repository.
- **E.** Diagrammi UML ed ER con i sorgenti Mermaid (`docs/diagrammi/`).
- **F.** Schermate dell'interfaccia con i relativi log (`docs/screenshot/`).
- **G.** Dichiarazione sull'uso di assistenti AI (`docs/uso-ai.md`).

### Allegato A – Documentazione dei tool

Per ciascun tool riporto la descrizione inviata al modello, i parametri di ingresso con il tipo e l'obbligatorietà, i campi restituiti, gli effetti sui dati e un esempio reale di invocazione con la risposta ottenuta (abbreviata). Le date si indicano nel formato AAAA-MM-GG e gli orari nel formato HH:MM. Le schede sono ricavate dagli schemi effettivi dei due server; gli esempi dei tool di scrittura sono stati eseguiti su una copia della base dati dell'ERP. Gli schemi JSON completi di ingresso e uscita sono nel file `docs/tool.md` del repository.

#### `veicolo`

*Server:* `golfo-biglietteria` · *Tipo:* lettura

*Descrizione:* Categoria, tariffa e cliente di un veicolo dall'archivio targhe, con il numero di viaggi.

| Parametro | Tipo | Obbligatorio |
|---|---|---|
| `targa` | testo | sì |

*Uscita:* `targa` (testo); `modello` (testo); `categoria` (testo); `biglietto` (testo); `tariffa` (testo); `residente` (sì/no); `lunghezza_m` (numero); `cliente` (testo); `viaggi` (intero); `ultimo_viaggio` (testo).

*Effetti sui dati:* nessuno (sola lettura).

*Esempio di invocazione:*

```json
{"targa": "BB333FF"}
```

*Risposta (estratto):*

```json
{
  "targa": "BB333FF",
  "modello": "Iveco Daily",
  "categoria": "commerciali",
  "biglietto": "COMM FINO 4.50 MT",
  "tariffa": "Residente (RES)",
  "residente": true,
  "lunghezza_m": 4.36,
  "cliente": "Caracciolo, Asmundo e Leone e figli",
  "viaggi": 3,
  "ultimo_viaggio": "2026-11-16 06:20"
}
```

#### `viaggi_veicolo`

*Server:* `golfo-biglietteria` · *Tipo:* lettura

*Descrizione:* Corse di un veicolo in un periodo (senza al: un solo giorno): data, ora, tratta, nave, numero di biglietto, imbarcato sì/no.

| Parametro | Tipo | Obbligatorio |
|---|---|---|
| `targa` | testo | sì |
| `dal` | testo | sì |
| `al` | testo | no |

*Uscita:* `targa` (testo); `dal` (testo); `al` (testo); `viaggi` (lista di {corsa, numero_biglietto, imbarcato, annullato, prezzo}).

*Effetti sui dati:* nessuno (sola lettura).

*Esempio di invocazione:*

```json
{"targa": "AA123BB", "dal": "2026-08-01", "al": "2026-08-31"}
```

*Risposta (estratto):*

```json
{
  "targa": "AA123BB",
  "dal": "2026-08-01",
  "al": "2026-08-31",
  "viaggi": [
    {
      "corsa": {
        "id_corsa": 135193,
        "data": "2026-08-15",
        "ora": "08:10",
        "partenza": "Ischia",
        "arrivo": "Pozzuoli",
        "nave": {
  …
```

#### `imbarcati_corsa`

*Server:* `golfo-biglietteria` · *Tipo:* lettura

*Descrizione:* Persone e veicoli per categoria imbarcati su una corsa (data e ora di partenza; porto se più corse alla stessa ora).

| Parametro | Tipo | Obbligatorio |
|---|---|---|
| `data` | testo | sì |
| `ora` | testo | sì |
| `partenza` | testo | no |

*Uscita:* `corsa` ({id_corsa, data, ora, partenza, arrivo, nave, partita}); `persone_imbarcate` (intero); `persone_vendute` (intero); `veicoli` (lista di {categoria, imbarcati, venduti}); `nota` (testo).

*Effetti sui dati:* nessuno (sola lettura).

*Esempio di invocazione:*

```json
{"data": "2026-08-15", "ora": "08:10"}
```

*Risposta (estratto):*

```json
{
  "corsa": {
    "id_corsa": 135193,
    "data": "2026-08-15",
    "ora": "08:10",
    "partenza": "Ischia",
    "arrivo": "Pozzuoli",
    "nave": {
      "codice": "ETT",
      "nome": "Etta"
    },
    "partita": true
  },
  …
```

#### `incassi`

*Server:* `golfo-biglietteria` · *Tipo:* lettura

*Descrizione:* Incassi della biglietteria in un periodo (senza al: un solo giorno), IVA inclusa, al netto degli annullamenti; nave e dettaglio facoltativi.

| Parametro | Tipo | Obbligatorio |
|---|---|---|
| `dal` | testo | sì |
| `al` | testo | no |
| `nave` | testo | no |
| `raggruppa_per` | testo | no |

*Uscita:* `dal` (testo); `al` (testo); `nave` ({codice, nome}); `criterio` (testo); `totale` (numero); `imponibile` (numero); `iva` (numero); `vendite` (intero); `annullamenti` (intero); `dettaglio` (lista di {voce, totale, imponibile}).

*Effetti sui dati:* nessuno (sola lettura).

*Esempio di invocazione:*

```json
{"dal": "2026-11-26", "al": "2026-11-26", "raggruppa_per": "modalita"}
```

*Risposta (estratto):*

```json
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
    {
      "voce": "Contanti",
  …
```

#### `confronta_incassi`

*Server:* `golfo-biglietteria` · *Tipo:* lettura

*Descrizione:* Confronta gli incassi di un periodo (senza al: un solo giorno) con le stesse date di un altro anno (default: l'anno precedente).

| Parametro | Tipo | Obbligatorio |
|---|---|---|
| `dal` | testo | sì |
| `al` | testo | no |
| `anno_confronto` | intero | no |

*Uscita:* `periodo` ({dal, al, nave, criterio, totale, imponibile, iva, vendite, annullamenti, dettaglio}); `confronto` ({dal, al, nave, criterio, totale, imponibile, iva, vendite, annullamenti, dettaglio}); `differenza` (numero); `variazione_percentuale` (numero); `nota` (testo).

*Effetti sui dati:* nessuno (sola lettura).

*Esempio di invocazione:*

```json
{"dal": "2026-11-26", "al": "2026-11-26"}
```

*Risposta (estratto):*

```json
{
  "periodo": {
    "dal": "2026-11-26",
    "al": "2026-11-26",
    "nave": null,
    "criterio": "Pagamenti per data di vendita, IVA inclusa, al netto degli annullamenti registrati nel periodo.",
    "totale": 7839.5,
    "imponibile": 6999.39,
    "iva": 840.11,
    "vendite": 200,
    "annullamenti": 7,
    "dettaglio": []
  },
  …
```

#### `cerca_sinistri`

*Server:* `golfo-erp` · *Tipo:* lettura

*Descrizione:* Sinistri protocollati o avvenuti in un periodo, oppure per targa, nave o stato.

| Parametro | Tipo | Obbligatorio |
|---|---|---|
| `dal` | testo | no |
| `al` | testo | no |
| `targa` | testo | no |
| `nave` | testo | no |
| `stato` | testo | no |

*Uscita:* `criterio` (testo); `sinistri` (lista di {protocollo, data_protocollo, data_evento, nave, luogo, tipo, evento, targa, biglietto, utente, valore, stato, esito, studio_legale}).

*Effetti sui dati:* nessuno (sola lettura).

*Esempio di invocazione:*

```json
{"dal": "2026-08-15", "al": "2026-08-15"}
```

*Risposta (estratto):*

```json
{
  "criterio": "Sinistri protocollati o avvenuti tra 2026-08-15 e 2026-08-15.",
  "sinistri": [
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
  …
```

#### `equipaggio`

*Server:* `golfo-erp` · *Tipo:* lettura

*Descrizione:* Equipaggio di turno su una nave in una data: mansione, dipendente, orario; assenti a parte.

| Parametro | Tipo | Obbligatorio |
|---|---|---|
| `nave` | testo | sì |
| `data` | testo | sì |

*Uscita:* `nave` ({codice, nome}); `data` (testo); `in_servizio` (lista di {mansione, dipendente, inizio, fine, durata, causale}); `assenti` (lista di {mansione, dipendente, inizio, fine, durata, causale}).

*Effetti sui dati:* nessuno (sola lettura).

*Esempio di invocazione:*

```json
{"nave": "Etta", "data": "2026-08-15"}
```

*Risposta (estratto):*

```json
{
  "nave": {
    "codice": "ETT",
    "nome": "Etta"
  },
  "data": "2026-08-15",
  "in_servizio": [
    {
      "mansione": "Comandante",
      "dipendente": "Luigi Contrafatto",
      "inizio": "07:25",
      "fine": "18:00",
      "durata": "10 h 35 min",
  …
```

#### `costo_personale`

*Server:* `golfo-erp` · *Tipo:* lettura

*Descrizione:* Costo del personale dai turni e dai contratti (ore ordinarie, straordinarie, notturne, buoni pasto) per nave o ufficio.

| Parametro | Tipo | Obbligatorio |
|---|---|---|
| `dal` | testo | sì |
| `al` | testo | sì |
| `unita` | testo | no |
| `raggruppa_per` | testo (predefinito: unita) | no |

*Uscita:* `dal` (testo); `al` (testo); `unita` (testo); `criterio` (testo); `costo` (numero); `ore_lavorate` (numero); `dettaglio` (lista di {voce, turni, ore_ordinarie, ore_straordinarie, ore_notturne, buoni_pasto, costo}).

*Effetti sui dati:* nessuno (sola lettura).

*Esempio di invocazione:*

```json
{"dal": "2026-08-01", "al": "2026-08-31", "unita": "Etta", "raggruppa_per": "mansione"}
```

*Risposta (estratto):*

```json
{
  "dal": "2026-08-01",
  "al": "2026-08-31",
  "unita": "M/N Etta",
  "criterio": "Turni di lavoro (escluse le assenze): ore ordinarie × costo orario, ore oltre la soglia giornaliera × costo straordinario, maggiorazioni notturna (22-6) e festiva, buono pasto per turni di almeno 6 ore.",
  "costo": 115960.28,
  "ore_lavorate": 3822.66,
  "dettaglio": [
    {
      "voce": "Marinaio",
      "turni": 177,
      "ore_ordinarie": 1266.48,
      "ore_straordinarie": 7.74,
  …
```

#### `acquisti`

*Server:* `golfo-erp` · *Tipo:* lettura

*Descrizione:* Ordini di acquisto in un periodo, per nave facoltativa, con totali per fornitore, categoria, nave o mese.

| Parametro | Tipo | Obbligatorio |
|---|---|---|
| `dal` | testo | sì |
| `al` | testo | sì |
| `nave` | testo | no |
| `raggruppa_per` | testo (predefinito: fornitore) | no |

*Uscita:* `dal` (testo); `al` (testo); `nave` ({codice, nome}); `criterio` (testo); `ordini` (intero); `imponibile` (numero); `iva` (numero); `totale` (numero); `dettaglio` (lista di {voce, ordini, imponibile}).

*Effetti sui dati:* nessuno (sola lettura).

*Esempio di invocazione:*

```json
{"dal": "2026-01-01", "al": "2026-11-27", "nave": "Michela", "raggruppa_per": "categoria"}
```

*Risposta (estratto):*

```json
{
  "dal": "2026-01-01",
  "al": "2026-11-27",
  "nave": {
    "codice": "MIC",
    "nome": "Michela"
  },
  "criterio": "Ordini di acquisto per data dell'ordine, esclusi annullati e bozze; una nave comprende tutti i suoi magazzini.",
  "ordini": 27,
  "imponibile": 23502.83,
  "iva": 5071.18,
  "totale": 28574.01,
  "dettaglio": [
  …
```

#### `registra_sinistro`

*Server:* `golfo-erp` · *Tipo:* **scrittura**, eseguita solo dopo la conferma dell'operatore

*Descrizione:* Protocolla un nuovo sinistro (tipo: Autovettura, Autocarro, Moto, Bus, Infortunio); il numero lo assegna il sistema.

| Parametro | Tipo | Obbligatorio |
|---|---|---|
| `data_evento` | testo | sì |
| `nave` | testo | sì |
| `tipo` | testo | sì |
| `evento` | testo | sì |
| `utente` | testo | sì |
| `targa` | testo | no |
| `biglietto` | testo | no |
| `luogo` | testo | no |
| `descrizione` | testo | no |
| `valore` | numero | no |

*Uscita:* `protocollo` (testo); `data_protocollo` (testo); `data_evento` (testo); `nave` ({codice, nome}); `luogo` (testo); `tipo` (testo); `evento` (testo); `targa` (testo); `biglietto` (testo); `utente` (testo); `valore` (numero); `stato` (testo); `esito` (testo); `studio_legale` (testo).

*Effetti sui dati:* Inserisce un protocollo nella sezione Sinistri. Il numero (`SN-{anno}-{progressivo}`) è assegnato dal sistema incrementando `sequential_numbers` nella stessa transazione (`BEGIN IMMEDIATE`), quindi due registrazioni concorrenti non ricevono lo stesso numero. Stato iniziale `aperto`, `created_by` = `assistente`. Rifiutata se esiste già un sinistro per la stessa targa e data dell'evento, se la nave non è nell'anagrafica comune o se la data è futura.

*Esempio di invocazione:*

```json
{"data_evento": "2026-11-20", "nave": "Luisa", "tipo": "Infortunio", "evento": "Caduta sulla scala passeggeri", "utente": "Anna Bianchi", "luogo": "scala passeggeri"}
```

*Risposta (estratto):*

```json
{
  "protocollo": "SN-2026-046",
  "data_protocollo": "2026-11-27",
  "data_evento": "2026-11-20",
  "nave": {
    "codice": "LUI",
    "nome": "Luisa"
  },
  "luogo": "scala passeggeri M/N Luisa",
  "tipo": "Infortunio",
  "evento": "Caduta sulla scala passeggeri",
  "targa": null,
  "biglietto": null,
  …
```

#### `collega_biglietto_sinistro`

*Server:* `golfo-erp` · *Tipo:* **scrittura**, eseguita solo dopo la conferma dell'operatore

*Descrizione:* Collega il numero di biglietto a un sinistro che non lo ha (non sostituisce un biglietto già presente).

| Parametro | Tipo | Obbligatorio |
|---|---|---|
| `protocollo` | testo | sì |
| `biglietto` | testo | sì |

*Uscita:* `protocollo` (testo); `data_protocollo` (testo); `data_evento` (testo); `nave` ({codice, nome}); `luogo` (testo); `tipo` (testo); `evento` (testo); `targa` (testo); `biglietto` (testo); `utente` (testo); `valore` (numero); `stato` (testo); `esito` (testo); `studio_legale` (testo).

*Effetti sui dati:* Valorizza il campo `biglietto` del sinistro (in `custom_fields`). Non sovrascrive: se il sinistro ha già un biglietto diverso la richiesta è rifiutata, se ha già lo stesso biglietto non cambia nulla. Il numero deve avere il formato dei biglietti (`GL` + 11 cifre).

*Esempio di invocazione:*

```json
{"protocollo": "SN-2026-028", "biglietto": "GL26020016646"}
```

*Risposta (estratto):*

```json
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
  "targa": "AA123BB",
  "biglietto": "GL26020016646",
  …
```
