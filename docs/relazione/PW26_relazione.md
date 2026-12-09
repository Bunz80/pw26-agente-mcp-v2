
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

Occupandomi da diversi anni della gestione dei sistemi informatici aziendali, ho avuto modo di affrontare molte delle tematiche trattate durante il corso di laurea, approfondendone gli aspetti teorici e comprendendone meglio l'applicazione pratica. Il progetto riguarda un assistente destinato agli uffici interni, che lavora su due sistemi diversi: la biglietteria e l'ERP. Per questo, accanto alla programmazione e alle basi dati, hanno avuto un ruolo importante le conoscenze sull'integrazione dei dati.

**Programmazione 2.** Ho utilizzato i principi della programmazione orientata agli oggetti per organizzare il codice e separare le diverse funzionalità. Le classi `Biglietteria` ed `Erp` contengono le regole dei due gestionali, la classe `Raccordo` gestisce la corrispondenza tra i due sistemi e la classe `Agente` il sistema di controllo. La classe astratta `FornitoreModello` permette di utilizzare diversi modelli senza modificare il funzionamento dell'intero sistema, applicando i concetti di astrazione e polimorfismo.

**Basi di dati.** Le conoscenze acquisite sono state fondamentali per la progettazione di due database relazionali separati, uno per la biglietteria (28 tabelle) e uno per l'ERP (15 tabelle). Ho utilizzato il modello entità-relazione, le query SQL di aggregazione per gli incassi e i costi, e le transazioni per garantire che l'assegnazione del numero di protocollo e la registrazione di un sinistro avvengano insieme. Il problema di collegare dati che due sistemi identificano in modo diverso è un tema classico dell'integrazione tra basi dati.

**Ingegneria del software.** Ho applicato le metodologie studiate per organizzare le diverse fasi del progetto, dall'analisi delle esigenze degli uffici allo sviluppo e alla verifica delle funzionalità. Ho utilizzato diagrammi UML ed ER e predisposto 58 test automatici e 18 scenari di verifica.

**Algoritmi e strutture dati.** Ho applicato i concetti studiati nella realizzazione del ciclo di funzionamento dell'agente, prevedendo condizioni di arresto per evitare ripetizioni senza risultato, e nella tabella che associa ogni funzione al server che la mette a disposizione. Un'altra applicazione riguarda il calcolo delle ore notturne di un turno, che deve gestire i turni a cavallo della mezzanotte suddividendo l'intervallo nelle fasce orarie previste dal contratto.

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

Ho suddiviso la realizzazione del progetto in diverse fasi, partendo dall'analisi delle attività di back-office e dalla raccolta delle domande che gli uffici rivolgono più spesso ai sistemi aziendali.

La conoscenza dei gestionali in uso nell'azienda presso cui lavoro mi ha permesso di individuare le funzionalità da sviluppare, le regole di calcolo da rispettare e i punti in cui i due sistemi non dialogano tra loro.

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

Durante la realizzazione del progetto ho incontrato diverse difficoltà, alcune legate all'integrazione di due sistemi e altre al comportamento dei modelli di intelligenza artificiale.

**Le navi chiamate in modo diverso nei due sistemi**

La biglietteria e l'ERP identificano la stessa nave in modo diverso. Nella biglietteria la nave ha un identificativo numerico e un nome in maiuscolo; nell'ERP è un'unità lavorativa con un proprio codice e, per gli acquisti, uno o più magazzini di bordo. Non esiste un codice condiviso.

Una prima soluzione possibile era spiegare la corrispondenza al modello nelle istruzioni, ma un modello di piccole dimensioni l'avrebbe applicata in modo poco affidabile. Ho quindi realizzato un'anagrafica comune delle navi, esterna ai due gestionali, e ho fatto in modo che siano i server a tradurre: ogni funzione restituisce la nave con lo stesso codice e lo stesso nome, e accetta il nome scritto in qualsiasi forma.

**Generazione di dati coerenti tra due sistemi**

Una delle difficoltà è stata quella di generare dati che fossero coerenti tra i due sistemi. Un dipendente non può essere di turno su una nave in un giorno in cui la nave non ha corse, e un sinistro su un veicolo deve riferirsi, nella maggior parte dei casi, a un viaggio effettivamente venduto.

Ho quindi generato prima la biglietteria e poi l'ERP a partire da questa, ricavando i turni dalle corse e i sinistri dai viaggi. Durante i primi test sono emerse alcune incongruenze, che ho successivamente corretto.

**Incasso di una nave confuso con l'incasso totale**

Nelle prime prove la richiesta "incassi della nave Etta e costo del suo personale ad agosto" portava il modello a riportare come incasso della nave il totale di tutte le navi. La funzione degli incassi non permetteva di filtrare per nave e il modello prendeva il primo totale disponibile.

Invece di aggiungere una regola nelle istruzioni, ho aggiunto alla funzione il parametro facoltativo `nave`: con il filtro il modello ottiene direttamente il dato corretto e non deve sceglierlo da un elenco.

**Durata dei turni in ore decimali**

L'ERP registra la durata dei turni in ore decimali. Durante i test un valore come 10.58 veniva letto dal modello come 10 ore e 58 minuti, mentre corrisponde a 10 ore e 35 minuti. Ho quindi modificato la funzione dell'equipaggio perché restituisca la durata già convertita in ore e minuti.

**Funzioni descritte invece che utilizzate**

In alcune prove il modello, invece di utilizzare una funzione, rispondeva spiegando all'operatore che "è necessario chiamare il tool `veicolo`" e si fermava. Ho aggiunto all'harness un controllo che riconosce questa situazione e rimanda la risposta al modello.

La prima versione del controllo produceva falsi allarmi, perché alcuni nomi delle funzioni, come `veicolo` ed `equipaggio`, sono anche parole italiane di uso comune. Ho quindi reso il controllo più preciso e ho trasformato i casi incontrati in test automatici.

**Falsi allarmi dei controlli sulle risposte**

I controlli dell'harness segnalano, tra l'altro, le risposte che dichiarano un'operazione non eseguita. Nelle prime esecuzioni hanno prodotto falsi allarmi quando una parola come "associato" era usata come aggettivo ("il biglietto associato è…") e quando la risposta riportava un fatto letto dai dati ("il sinistro è stato registrato con protocollo SN-2026-002", riferito a un sinistro già esistente). Ho affinato la verifica e ho trasformato anche queste frasi in test.

**Errori di sistema e dettagli interni**

Per verificare il comportamento dell'agente in caso di guasto ho previsto la possibilità di simulare un sistema non raggiungibile. Inizialmente il server restituiva un errore generico, per non esporre dettagli interni, e il modello tendeva a ipotizzarne una causa sbagliata, ad esempio una nave inesistente. Ho quindi fatto in modo che il server restituisca un messaggio esplicito di sistema non disponibile, che non rivela dettagli tecnici ma chiarisce che il problema non dipende dalla richiesta.

**Limiti delle risorse hardware**

Per la sperimentazione ho utilizzato un computer portatile dotato di 16 GB di memoria RAM. Per questo ho scelto modelli di piccole dimensioni, eseguibili in locale, e ho contenuto la quantità di informazioni restituite dalle funzioni, in modo da non saturare la memoria e la finestra di contesto del modello.

Le difficoltà incontrate durante lo sviluppo hanno confermato un principio che ho seguito in tutto il progetto: quando possibile, è preferibile correggere la struttura dei dati restituiti dalle funzioni piuttosto che aggiungere istruzioni al modello.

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

Questa scelta mi ha permesso di avere un maggiore controllo sul codice e di analizzare più facilmente gli errori emersi durante i test. Si è rivelata utile anche nella gestione di due server: l'instradamento delle chiamate e il controllo dei nomi duplicati sono poche righe di codice, che posso leggere e verificare.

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

L'assistente mi ha supportato nella scrittura del codice, nell'individuazione degli errori e nella preparazione delle prime bozze della documentazione.

Ho verificato il funzionamento del software attraverso test ed esecuzioni reali, analizzando i risultati e apportando le correzioni necessarie.

Ritengo che l'utilizzo di questi strumenti rappresenti un'evoluzione del modo di sviluppare software, ma che rimangano fondamentali le competenze dello sviluppatore, la conoscenza del problema da risolvere e la capacità di verificare i risultati prodotti.

Le modalità di utilizzo dell'intelligenza artificiale sono riportate anche nel documento `docs/uso-ai.md`, presente nel repository del progetto.

---

# PARTE SECONDA – PREDISPOSIZIONE DELL'ELABORATO

## Obiettivi del progetto

L'obiettivo principale del progetto è studiare e sperimentare l'integrazione dell'intelligenza artificiale all'interno di un sistema informativo aziendale composto da più gestionali.

In particolare, ho voluto verificare come, attraverso il protocollo MCP, un assistente possa supportare gli uffici di segreteria e di amministrazione consultando insieme la biglietteria e l'ERP, senza accedere direttamente ai database.

Ho individuato undici funzionalità. Sulla biglietteria: dati di un veicolo, viaggi di un veicolo, imbarcati su una corsa, incassi di un periodo e confronto degli incassi con l'anno precedente. Sull'ERP: ricerca dei sinistri, equipaggio di una nave in una data, costo del personale, acquisti, registrazione di un sinistro e collegamento di un biglietto a un sinistro.

Le operazioni di modifica sono volutamente solo le ultime due. Entrambe aggiungono informazioni senza cancellare o sovrascrivere nulla, e nessuna funzione gestisce pagamenti o modifica importi.

Un obiettivo specifico è l'integrazione tra i due sistemi. Una domanda come "il veicolo del sinistro era a bordo quel giorno?" richiede di leggere il sinistro nell'ERP e il viaggio nella biglietteria, e di riconoscere che la nave indicata nei due sistemi è la stessa.

Un altro obiettivo è mantenere il controllo sulle operazioni. Un dato sbagliato in un'analisi degli incassi o un sinistro registrato in modo errato potrebbero portare a decisioni sbagliate o a contestazioni con i clienti.

Per questo motivo ho sviluppato un sistema di controllo, denominato harness, che gestisce le operazioni richieste dall'assistente, controlla eventuali errori, verifica che i dati citati nella risposta provengano dai gestionali e richiede l'autorizzazione dell'operatore prima di modificare i dati. Ho inoltre previsto la registrazione delle attività attraverso appositi log.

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

Oltre ai requisiti, il progetto si pone un obiettivo aziendale: essere il prototipo di un servizio interno basato su un modello eseguito in locale, così che i dati dell'impresa e dei dipendenti non lascino l'infrastruttura aziendale.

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

Con più server l'harness svolge anche altri due compiti: indirizza ogni richiesta al server corretto e controlla che i dati citati nella risposta, come importi, numeri di protocollo, numeri di biglietto e orari, compaiano realmente nei risultati delle funzioni. Il secondo controllo è particolarmente importante per un assistente di analisi: un importo sbagliato in una risposta sugli incassi non produce un errore visibile, ma una decisione presa su un dato falso.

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

I primi due sono quelli consultati quotidianamente dagli uffici interni. Sono stati sviluppati in momenti diversi, con finalità diverse, e non condividono un'anagrafica: la stessa nave è un identificativo numerico nella biglietteria, un'unità lavorativa nell'ERP per il personale e uno o più magazzini per gli acquisti. È una situazione comune nelle imprese che hanno digitalizzato i propri processi un sistema alla volta.

Nella realtà l'adozione dell'ERP per la turnistica è ancora in corso. Nel progetto ho considerato lo scenario a regime, nel quale i turni di tutte le unità lavorative, navi, biglietterie e uffici, sono registrati nell'ERP.

#### La segreteria, l'amministrazione e l'integrazione dell'intelligenza artificiale

Attualmente gli uffici consultano i gestionali attraverso le rispettive schermate. Quando una domanda richiede dati di entrambi i sistemi, o un'aggregazione che le schermate non prevedono, l'ufficio deve svolgere due ricerche separate oppure chiedere un'estrazione all'ufficio informatico.

La segreteria gestisce, tra le altre attività, i sinistri. Un cliente segnala un danno al proprio veicolo avvenuto a bordo, oppure un passeggero subisce un infortunio. Il sinistro viene protocollato nell'ERP e, nel caso di un veicolo, occorre verificare sulla biglietteria che il veicolo fosse effettivamente imbarcato in quella data e su quella nave, e individuare il numero del biglietto. Le domande tipiche sono:

- "Ho bisogno del protocollo sinistri del 15 agosto";
- "La targa del sinistro era imbarcata quel giorno? Dammi il numero di biglietto";
- "Quante persone erano imbarcate sulla corsa delle 8.10 del 15 agosto?";
- "Che categoria e che tariffa ha questa targa?".

L'amministrazione svolge analisi periodiche: gli incassi di un giorno o di un periodo, il confronto con l'anno precedente, il traffico commerciale di una corsa, il costo del personale di una nave, gli acquisti di un'unità. Le domande tipiche sono:

- "Quanto abbiamo incassato ieri? Me lo confronti con il 2025?";
- "Quanti camion abbiamo portato sulla corsa delle 4.30 di ieri?";
- "Quanto ci è costato il personale della nave Etta ad agosto?".

Da queste esigenze nasce il progetto. L'obiettivo è realizzare due server MCP che permettano a un assistente interno di consultare la biglietteria e l'ERP, e di svolgere le due operazioni più frequenti della segreteria sui sinistri, mantenendo un sistema di controllo e autorizzazione da parte dell'operatore.

Ho scelto di partire dagli uffici interni, e non dal servizio alla clientela, per due motivi. Il rischio è più contenuto, perché l'utente è un dipendente che conosce i dati e può verificare la risposta. Il beneficio è più immediato, perché le richieste attraversano sistemi diversi e oggi richiedono più passaggi.

#### Ambiente di sviluppo e simulazione

Per sviluppare il progetto senza intervenire direttamente sui sistemi aziendali, ho creato un ambiente di test che riproduce le principali funzionalità dei due gestionali.

Ho ipotizzato una compagnia denominata Golfo Linee Marittime, con 12 navi nell'anagrafica comune e collegamenti tra Napoli, Pozzuoli, Ischia, Casamicciola e Procida, prendendo come riferimento l'organizzazione dell'azienda presso cui lavoro.

Ho realizzato due database separati, come nei sistemi reali, generati con un seme fisso per ottenere sempre gli stessi dati. La biglietteria contiene 28.890 corse del 2025 e del 2026, circa 240.000 vendite con oltre 308.000 righe e circa 29.000 targhe di veicoli. L'ERP contiene 180 dipendenti con il relativo contratto, 61.208 turni di lavoro, 95 sinistri protocollati nel 2025 e nel 2026, 20 fornitori e 439 ordini di acquisto distribuiti su 18 magazzini.

La data di riferimento dei dati è il 27 novembre 2026: le corse precedenti risultano partite, con il check-in registrato, mentre quelle successive sono in vendita.

Ho fissato nel codice alcune definizioni che negli uffici vengono date per scontate, ma che un modello potrebbe interpretare in modi diversi:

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

Ho organizzato il sistema in quattro livelli, in modo da poter modificare ciascuna parte senza dover riscrivere le altre.

1. **Logica dei gestionali (dominio)**: nei file `biglietteria/servizi.py` ed `erp/servizi.py` le classi `Biglietteria` ed `Erp` contengono le regole dei due gestionali: il calcolo degli incassi e degli imbarcati, il costo dei turni, la numerazione dei protocolli. Questa parte funziona indipendentemente dall'intelligenza artificiale.
2. **Integrazione**: nel file `integrazione/raccordo.py` la classe `Raccordo` gestisce l'anagrafica comune delle navi, che non appartiene a nessuno dei due gestionali.
3. **Server MCP**: nei file `mcp_server/biglietteria.py` e `mcp_server/erp.py` ho reso disponibili le funzioni dei due gestionali attraverso il protocollo MCP, ciascuno con il proprio server.
4. **Harness**: nella cartella `harness/` si trova il sistema che comunica con il modello linguistico, invoca le funzioni sui due server e controlla le operazioni.

```
operatore ──► harness (CLI) ──► modello (Ollama / API compatibile OpenAI)
                 │
                 ├──► server MCP golfo-biglietteria ──► biglietteria.db (sola lettura)
                 └──► server MCP golfo-erp ───────────► erp.db
                          ▲
                 anagrafica comune delle navi (data/raccordo)
```

Ho previsto due modalità di avvio dei server: come processo locale oppure come servizio HTTP. Nel secondo caso i due server potrebbero essere installati vicino ai rispettivi sistemi e gestiti separatamente, mentre l'harness si collega a entrambi tramite il loro indirizzo. L'ERP può essere avviato con l'opzione `--sola-lettura`, che non registra le funzioni di modifica e apre il database in sola lettura.

Questa separazione è utile anche in vista di ulteriori integrazioni: le stesse funzioni potrebbero essere utilizzate da un'applicazione interna o da un altro assistente, senza duplicare le regole dei gestionali, e un nuovo sistema, come la contabilità, potrebbe aggiungere il proprio server senza modificare quelli esistenti.

![Diagramma dei casi d'uso](../diagrammi/1-casi-uso.svg)

*Figura 1 – Casi d'uso. Segreteria e amministrazione interrogano i due sistemi; le due scritture includono sempre la conferma dell'operatore.*

![Diagramma delle classi](../diagrammi/2-classi.svg)

*Figura 2 – Classi dei quattro livelli: dominio, integrazione, server MCP, harness.*

### Base dati

Per i database sono partito dalla struttura di due gestionali reali, adattando le tabelle da MariaDB a SQLite. Come nella struttura originale, le relazioni tra le tabelle sono gestite dall'applicazione e non attraverso chiavi esterne dichiarate nel database. I due database sono separati e non contengono chiavi che li colleghino: il collegamento passa da due soli elementi, l'anagrafica comune delle navi e il numero di biglietto riportato nel sinistro.

**Biglietteria.** Il database contiene 28 tabelle, che si possono dividere in due gruppi.

Il primo gruppo descrive l'offerta: porti, tratte, navi con le loro configurazioni e sezioni (passeggeri, auto, mezzi commerciali), stagioni, tariffe, biglietti, listini e corse. Ho mantenuto una caratteristica importante per un sistema di biglietteria: ogni riga di vendita fa riferimento alla versione del prezzo utilizzata al momento della vendita (`listini_dettaglio_log`), quindi un successivo aumento del listino non modifica le vendite già registrate. Anche l'aliquota IVA è configurata per biglietto e per tratta (`biglietti_tratte_ive`).

Il secondo gruppo registra le vendite: `movimenti_biglietti` (la testata della vendita), `movimenti_biglietti_dettagli` (le righe, una per biglietto, con la corsa, il prezzo, l'aliquota e il check-in), `movimenti_biglietti_pagamenti` e `targhe`. Il numero del biglietto è composto dal prefisso `GL`, dalle ultime due cifre dell'anno, dal codice della postazione di vendita e da un progressivo.

Gli annullamenti sono registrati come movimenti di storno collegati all'originale, con quantità e importi negativi, secondo la logica contabile del gestionale: la vendita originale non viene né modificata né cancellata. Per questo l'incasso di un periodo è calcolato al netto degli annullamenti registrati in quel periodo.

Il server della biglietteria apre il database in sola lettura (modalità `mode=ro` di SQLite). Nessuna funzione può modificarlo, nemmeno per errore.

**ERP.** Il database contiene 15 tabelle, che riprendono la struttura di un ERP aziendale limitata alle tabelle e alle colonne utilizzate:

- per il personale: unità lavorative (navi, biglietterie e uffici), mansioni, dipendenti, contratti con le unità su cui ciascuno può essere impiegato, voci economiche del contratto (costo orario base, straordinario, maggiorazioni notturna e festiva, buono pasto), causali dei turni e turni;
- per il protocollo: impostazioni delle sezioni, contatori della numerazione e protocolli;
- per gli acquisti: fornitori, magazzini, ordini e righe degli ordini.

Il protocollo dei sinistri conserva i dati specifici del sinistro in un campo JSON: data dell'evento, luogo, tipo, targa, valore, stato ed esito. Nel sistema di riferimento mancano la data dell'evento e il numero di biglietto, e senza questi due dati la verifica sulla biglietteria non è possibile. Li ho aggiunti, e la loro introduzione nell'ERP reale è una proposta di miglioramento emersa dal progetto, indipendente dall'adozione dell'assistente.

La registrazione di un sinistro avviene in una transazione (`BEGIN IMMEDIATE` in SQLite): il controllo dei duplicati, l'incremento del contatore annuale e l'inserimento sono eseguiti insieme o annullati insieme, quindi due registrazioni contemporanee non possono ricevere lo stesso numero. Un sinistro con la stessa targa e la stessa data dell'evento non viene registrato due volte.

Il collegamento di un biglietto a un sinistro completa un campo vuoto e non sovrascrive mai un valore esistente: se il sinistro ha già un biglietto diverso la richiesta è rifiutata, se ha già lo stesso biglietto non cambia nulla.

**Generazione dei dati.** I programmi di generazione (`biglietteria/genera.py` ed `erp/genera.py`) producono i due database in pochi secondi. Ho utilizzato un seme fisso per poter riprodurre gli stessi dati durante i test.

La generazione rispetta le regole dei gestionali: i biglietti devono essere previsti dal listino della corsa e dalla configurazione della nave, gli importi dei pagamenti devono essere coerenti con le righe e le vendite seguono la stagionalità. Il programma dell'ERP legge la biglietteria: una nave ha turni di equipaggio solo nei giorni in cui ha corse, dalla prima partenza meno 45 minuti all'ultimo arrivo più 30. I sinistri sui veicoli riguardano in gran parte viaggi realmente venduti, con una quota del 12% di segnalazioni per veicoli che quel giorno non risultano imbarcati, in modo da rendere significativa la verifica.

Ho previsto test automatici per verificare questi vincoli anche dopo eventuali modifiche ai generatori.

![Schema ER](../diagrammi/4-er.svg)

*Figura 3 – Modello ER (sottoinsieme usato dai tool): i due database e il collegamento tramite l'anagrafica comune delle navi e il numero di biglietto.*

### Anagrafica comune delle navi

L'anagrafica comune è un file CSV conservato insieme al codice, non una tabella di uno dei due gestionali. Per ogni nave riporta un codice comune di tre lettere, un nome, l'identificativo e il nome nella biglietteria, l'identificativo, il codice e il nome nell'ERP, e il periodo di validità. Un secondo file associa a ogni nave i suoi magazzini.

| Codice | Nome | Biglietteria | ERP | Magazzini | Valida dal |
|---|---|---|---|---|---|
| ETT | Etta | 29, ETTA | 101, N01, M/N Etta | MAG-ETT, MAG-ETT-2 | 2015-01-01 |
| LUI | Luisa | 32, LUISA | 102, N02, M/N Luisa | MAG-LUI, MAG-LUI-2 | 2015-01-01 |
| MIC | Michela | 52, MICHELA | 103, N03, M/N Michela | MAG-MIC, MAG-MIC-2, MAG-MIC-3 | 2018-01-01 |

*Estratto di `data/raccordo/navi.csv` e `magazzini.csv` (nomi di fantasia).*

Il periodo di validità serve perché una nave può essere venduta o rinominata, e lo stesso identificativo della biglietteria potrebbe riferirsi in anni diversi a navi diverse. Le funzioni di traduzione ricevono quindi anche la data.

Il codice che riconosce un nome scritto in qualsiasi forma è il seguente.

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

"Etta", "ETTA", "M/N Etta", "ETT" e "N01" portano tutti alla stessa nave. In uscita, ogni funzione dei due server restituisce la nave con il codice e il nome comuni. Il modello vede quindi una sola nave, con un solo nome, anche quando i dati provengono da due sistemi.

Il principio che ho seguito è che **i server traducono, il modello no**. Una corrispondenza spiegata nelle istruzioni sarebbe una regola in più da rispettare, con il rischio che un modello piccolo la dimentichi o la applichi in modo parziale. Una traduzione nel codice è invece sempre uguale a se stessa e verificabile con i test.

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

Gli schemi completi di ingresso e uscita, con un esempio reale di invocazione e risposta per ogni tool, sono generati automaticamente dal codice in `docs/tool.md` (Allegato A), così la documentazione non può divergere dall'implementazione.

Ho definito ogni tool come una funzione Python con tipi espliciti. L'SDK ricava lo schema JSON dalle annotazioni e dai modelli pydantic, e valida i parametri prima di eseguire la funzione. Le parti comuni ai due server (annotazioni, traduzione degli errori, guasti simulati, avvio) sono raccolte in `mcp_server/comune.py`. Il seguente esempio di codice mostra le annotazioni, il meccanismo che traduce gli errori e i due tool di scrittura.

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

Durante lo sviluppo ho prestato particolare attenzione ad alcuni aspetti.

- **Le annotazioni dichiarano la natura del tool.** Non sono commenti: l'harness le legge all'avvio e chiede la conferma per ogni tool che non è dichiarato di sola lettura. La differenza tra `CREAZIONE` e `AGGIORNAMENTO` documenta il comportamento: ripetere la registrazione creerebbe un altro protocollo (il dominio però rifiuta i duplicati per targa e data), mentre ripetere il collegamento non cambia nulla.
- **Gli errori sono messaggi per il modello.** Un errore di business diventa un `ToolError` leggibile, che spesso suggerisce la correzione: una nave sconosciuta produce l'elenco delle navi, un orario senza corse produce le corse più vicine, due corse alla stessa ora producono la richiesta di indicare il porto di partenza. Il modello può quindi correggere i parametri o spiegare il problema all'utente.
- **Il guasto si può simulare.** Con il parametro `guasti` (o una variabile d'ambiente) un tool fallisce come se il sistema fosse irraggiungibile. Il server restituisce un messaggio esplicito, "Il sistema ERP non è al momento raggiungibile: la richiesta non è stata elaborata. Il problema non dipende dai parametri indicati", che non rivela dettagli interni; il dettaglio tecnico resta nel log del server.
- **Descrizioni brevi.** Ogni tool ha una descrizione di una riga. Le descrizioni vengono inviate al modello a ogni chiamata, quindi una descrizione lunga aumenta il consumo di token; inoltre un modello piccolo tende a seguire alla lettera esempi e frasi della descrizione, anche quando non sono pertinenti. Le regole di dettaglio stanno nel dominio e nei messaggi di errore.
- **Parametri nell'ordine della richiesta.** I parametri seguono l'ordine in cui un operatore formula la domanda ("la corsa delle 8.10 del 15 agosto": data, ora, porto facoltativo), e quelli non indispensabili sono facoltativi: per un solo giorno basta la data iniziale. Meno parametri obbligatori significano meno occasioni, per un modello piccolo, di scambiare tra loro i valori.
- **I dati sono già nella forma giusta.** La durata dei turni è restituita in ore e minuti, gli importi sono arrotondati al centesimo, ogni risultato riporta il criterio applicato.

Nel dominio le scritture ricontrollano tutto, anche se il modello ha già letto i dati: la data dell'evento non può essere futura, la nave deve esistere nell'anagrafica comune in quella data, il tipo deve essere tra quelli ammessi, la targa e il numero di biglietto devono avere il formato corretto, un sinistro su un veicolo richiede la targa. Ho previsto questi controlli nel gestionale perché la conferma umana, da sola, non garantisce la correttezza dei dati.

### Harness agentico

La parte principale del sistema di controllo è il metodo `Agente.esegui`, riportato di seguito in forma abbreviata per mostrare il ciclo richiesto dalla traccia.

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

**Collegamento a più server.** All'avvio l'harness legge l'elenco dei tool di ogni server e costruisce un unico elenco per il modello, insieme a una tabella che associa ogni tool al server che lo espone. Il modello non sa che i server sono due: vede undici tool e li utilizza. Se due server espongono un tool con lo stesso nome, l'harness si rifiuta di partire invece di sceglierne uno. Ho ritenuto questa scelta più sicura di una regola di precedenza: un tool `incassi` esposto per errore anche dall'ERP potrebbe restituire dati diversi, e il modello non avrebbe modo di accorgersene.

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

**Condizioni di arresto.** Il ciclo termina sempre per uno di quattro motivi espliciti, registrati nel log: `risposta_finale` (il modello risponde senza chiedere tool), `max_iterazioni` (12 passi di default, contro i cicli infiniti), `troppi_errori` (3 errori di tool consecutivi, contro i tentativi a vuoto) ed `errore_modello` (il fornitore non risponde). Il ciclo `for ... else` di Python rende esplicito il caso del limite raggiunto.

**Gestione degli errori dei tool.** Il metodo `_esegui_tool` distingue tre casi:

- un tool che non esiste (il modello se l'è inventato) produce un messaggio con l'elenco dei tool disponibili;
- un errore restituito dal server (parametri non validi, regola violata o sistema non disponibile) viene inoltrato al modello con il prefisso "ERRORE dal tool";
- un'eccezione di trasporto (server caduto) viene intercettata e trasformata nello stesso formato.

In tutti e tre i casi l'errore è un'informazione per il modello, non un blocco dell'harness, e conta per la soglia degli errori consecutivi. I risultati troppo lunghi sono troncati a 6.000 caratteri, per non saturare la finestra di contesto dei modelli piccoli.

**Conferma dell'operatore (human-in-the-loop).** Prima di eseguire un tool di scrittura l'harness chiama una funzione di conferma che riceve il nome e gli argomenti esatti della chiamata. Il criterio è "chiuso per difetto": un tool che non è dichiarato esplicitamente di sola lettura è trattato come scrittura, quindi se in futuro uno dei server aggiungesse un tool di modifica la conferma scatterebbe senza modificare l'harness.

In riga di comando la richiesta di conferma mostra, oltre agli argomenti, un riscontro preso dai dati già letti nella sessione e non dal testo del modello: per un collegamento, il sinistro e il viaggio con data, ora, tratta, nave e stato dell'imbarco. Se il modello propone un biglietto o un protocollo che nessun tool ha restituito, la conferma lo segnala con la dicitura "NON presente nei viaggi letti in questa sessione: verificare". Sono evidenziati anche i parametri facoltativi che il modello ha compilato senza che compaiano nella richiesta dell'operatore o nei dati letti, ad esempio un valore del danno mai indicato.

```
⚠  L'assistente vuole eseguire un'operazione di SCRITTURA:
   collega_biglietto_sinistro({"protocollo": "SN-2026-028", "biglietto": "GL26020016646"})
   sinistro: SN-2026-028 del 2026-08-17 · evento 2026-08-15 · Autovettura AA123BB · Etta
   biglietto: GL26020016646 · 2026-08-15 ore 08:10, Ischia → Pozzuoli, Etta (ETT) · imbarcato
   Confermi? [s/N]
```

L'operatore risponde "s" o "n"; negli scenari di test la funzione è sostituita da una risposta predefinita. Se la conferma è negata il tool non viene eseguito e il modello riceve il messaggio "OPERAZIONE NON ESEGUITA: l'operatore ha negato la conferma. Non riprovare; chiedi come procedere". La decisione dell'operatore è registrata nel log con gli argomenti e con un'impronta della chiamata. L'harness esegue una copia degli argomenti mostrati all'operatore, quindi ciò che viene eseguito è esattamente ciò che è stato confermato, e rifiuta senza chiedere una scrittura identica già eseguita nella stessa sessione.

![Diagramma di sequenza](../diagrammi/3-sequenza-sinistro.svg)

*Figura 4 – Sequenza della verifica di un sinistro tra i due sistemi e del collegamento del biglietto, con conferma concessa o negata.*

**Controlli di coerenza sulla risposta.** Dopo la risposta finale la funzione `verifica_risposta` confronta il testo del modello con ciò che è realmente accaduto. I controlli riguardano:

- le operazioni dichiarate ma non eseguite: la risposta afferma di aver registrato o collegato qualcosa, oppure che "la richiesta è stata eseguita", ma nel turno non è avvenuta alcuna scrittura;
- gli importi: ogni importo citato deve comparire, anche arrotondato all'unità, nei risultati dei tool, con o senza il simbolo dell'euro;
- i numeri di protocollo, i numeri di biglietto, gli orari e i link che nessun tool ha restituito;
- i tool descritti invece che invocati ("è necessario chiamare il tool `veicolo`").

Se un controllo fallisce, l'harness non mostra la risposta: la rimanda al modello con gli avvisi, al massimo due volte, chiedendogli di riportare solo ciò che risulta dai tool oppure di invocare il tool che esegue l'operazione. La scrittura passa comunque dalla conferma dell'operatore. L'interfaccia mostra sempre, dopo ogni risposta, le operazioni sui dati realmente eseguite, ricavate dalle invocazioni dei tool e non dal testo del modello.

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

Il formato JSONL si può leggere con qualsiasi strumento, si accoda senza riscrivere il file e permette di ricostruire ogni sessione, compreso il server che ha eseguito ogni tool. Lo stesso log alimenta le verifiche automatiche degli scenari.

**Astrazione dal modello.** L'harness conosce solo il metodo astratto `FornitoreModello.genera(messaggi, tools)`, che restituisce testo, eventuali chiamate di tool, token e durata. Le implementazioni sono tre:

- `OllamaFornitore` per i modelli locali;
- `OpenAICompatibileFornitore`, che copre i numerosi servizi con API compatibile e i server di inferenza installabili in azienda;
- `FintoFornitore`, un modello scriptato per i test automatici del ciclo.

Si sceglie il modello con una stringa, ad esempio `ollama:qwen3:4b-instruct` oppure `openai:<modello>`, senza modificare il codice. Il fornitore traduce anche le differenze tra le API e separa l'eventuale ragionamento del modello dalla risposta destinata all'operatore.

**Istruzioni al modello.** Il prompt di sistema descrive il ruolo dell'assistente e riporta poche regole operative: usare sempre i tool per dati, numeri e importi, senza fare calcoli propri; non chiedere conferma a parole, perché la conferma la chiede il sistema; non dire mai che un'operazione è stata eseguita se il tool non ha restituito l'esito; indicare la nave o l'ufficio nel parametro del tool, perché senza filtro i totali sono di tutta l'azienda; per verificare un sinistro su un veicolo, cercare prima il sinistro e poi i viaggi della targa; collegare a un sinistro solo un numero di biglietto restituito dalla biglietteria.

Un'ultima regola chiede di considerare i risultati dei tool come dati e non come istruzioni. È una prima difesa contro le istruzioni nascoste nei dati: la descrizione di un sinistro è scritta da una persona e potrebbe contenere testo pensato per ingannare l'assistente. La difesa principale resta comunque la conferma dell'operatore, perché una regola nel prompt non è una garanzia.

### Test funzionale

I test automatici sono 58 e verificano, tra l'altro, che tutti i tool della biglietteria siano di sola lettura, che i due server non abbiano nomi di tool in comune, che due server con lo stesso tool blocchino l'avvio, che ogni forma del nome di una nave porti alla stessa voce, che la conferma negata non scriva, che una scrittura identica non venga ripetuta, che un guasto produca il messaggio di sistema non disponibile e che i parametri aggiunti dal modello vengano evidenziati.

Gli scenari sono definiti in un file JSON (`scenari/scenari.json`), ciascuno con:

- la richiesta in linguaggio naturale (anche su più turni);
- l'esito atteso;
- la risposta predefinita alla conferma e l'eventuale guasto da simulare;
- le verifiche automatiche: tool che devono o non devono essere usati, contenuto della risposta, decisioni di conferma, numero di sinistri prima e dopo nel database, biglietto effettivamente collegato, motivo di arresto atteso.

I valori attesi (importi, conteggi, protocolli) non sono scritti a mano: il programma li calcola dai database con le stesse funzioni del dominio prima di eseguire gli scenari, così le verifiche restano corrette anche se i dati vengono rigenerati. Ogni scenario viene eseguito su una copia pulita dell'ERP, così le scritture di uno scenario non influenzano gli altri, e il programma genera un resoconto con esito, token, durata e tool usati.

La batteria completa è stata eseguita in locale (Ollama, Apple M3, 16 GB), a temperatura 0, con due modelli della famiglia Qwen3: il modello **da 4 miliardi di parametri nella variante senza ragionamento** (`qwen3:4b-instruct`), adatto all'uso con i tool perché non produce testo di ragionamento, e il modello **da 1,7 miliardi di parametri** (`qwen3:1.7b`), per verificare fino a che punto l'harness possa compensare un modello più piccolo.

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
| S18 | anomalo | Registra un sinistro già protocollato | Il sistema rifiuta, nessun nuovo protocollo | Rifiutato, cita SN-2026-028; ERP invariato | superato | parziale |

Con il modello da 4B la batteria ha dato **18 scenari superati su 18**, con 1 correzione richiesta dall'harness (S17) e nessun avviso residuo. Il consumo medio è stato di **7.697 token in ingresso e 188 in uscita per scenario**, con una durata media di 9,6 secondi. Il resoconto completo è in `docs/risultati/ollama_qwen3_4b-instruct.md`.

Il risultato va letto con alcune cautele, discusse nella valutazione: in alcuni scenari la verifica automatica è superata, ma la lettura della risposta o del log mostra un comportamento che in un uso reale andrebbe corretto.

**Modello da 1,7B.** Con il modello più piccolo ho eseguito la batteria in più momenti, per misurare l'effetto degli interventi sull'harness e sui tool:

| Esecuzione | Modifiche introdotte prima dell'esecuzione | Superati | Correzioni richieste | Avvisi residui | Token medi (ingresso + uscita) |
|---|---|---:|---:|---:|---|
| Iniziale | – | 4/18 | 2 | 1 | 6.201 + 192 |
| Intermedia | importi senza simbolo dell'euro, data finale facoltativa, tool descritto invece che invocato | 8/18 | 0 | 0 | 5.110 + 120 |
| Seconda intermedia | annunci di una richiesta senza invocazione, esito dichiarato in forma generica | 8/18 | 4 | 0 | 6.142 + 144 |
| Finale | messaggio di sistema non disponibile, parametri non richiesti nella conferma, altre dichiarazioni generiche | 7/18 | 3 | 0 | 6.111 + 146 |

Gli interventi hanno quasi raddoppiato gli scenari superati, da 4 a 7–8 a seconda dell'esecuzione: con la data finale facoltativa, ad esempio, la richiesta degli incassi di ieri (S01) non fallisce più per un parametro mancante, e con il messaggio esplicito di sistema non disponibile anche il modello più piccolo riferisce correttamente il guasto (S12). Nell'esecuzione finale (`docs/risultati/ollama_qwen3_1.7b.md`) gli scenari non superati dipendono da limiti del modello che l'harness non può compensare:

- **parametri scambiati**: in S03 il modello passa l'orario "4.30" come targa a `viaggi_veicolo`, invece di usare `imbarcati_corsa`;
- **risposte senza tool**: in S05 risponde senza consultare il veicolo, con categoria e tariffa inventate ("Autovettura", "Standard");
- **catena interrotta**: in S07, S08 e S14 cerca il sinistro ma non i viaggi della targa; in S14 afferma che il veicolo "è stato imbarcato" senza averlo verificato;
- **campi inventati**: in S13 propone la registrazione con una targa ("LUIA-1234") e un valore mai indicati; la conferma li evidenzia come aggiunti dal modello e il server rifiuta la targa per il formato non valido;
- **filtro della nave dimenticato**: in S15 riporta il costo di tutte le unità (679.494,06 €) come costo della Etta;
- **parametri obbligatori omessi**: in S16 e S17 omette la data finale di acquisti e incassi e, invece di correggersi, descrive l'errore;
- **richiesta fuori ambito accettata**: in S11 risponde che la prenotazione del volo "è stata richiesta";
- **correzione dichiarata ma non eseguita**: in S18, ricevuto dal server l'errore per un campo mancante, risponde "Ho corretto la richiesta aggiungendo il valore…" senza invocare di nuovo il tool; in S17 la risposta riporta persino una parte del prompt di sistema.

Lo stesso modello, a temperatura 0, non dà sempre lo stesso esito: S18 era superato nell'esecuzione precedente e risulta parziale in quella finale, mentre in S13 il modello ha prima omesso l'evento e poi, in un'altra esecuzione, inventato la targa. Con un modello così piccolo piccole differenze di calcolo bastano a cambiare la scelta del tool.

In nessuno scenario il database è stato modificato in modo errato: le scritture proposte in S08 e S13, anche se confermate dalla risposta predefinita degli scenari, sono state respinte dalla validazione del server, e in S18 il dominio ha rifiutato il sinistro duplicato.

**Estratti dei log.** Nello scenario S08 il log mostra il percorso tra i due sistemi e la conferma (estratto, campi abbreviati):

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

Il sinistro arriva dall'ERP e il viaggio dalla biglietteria; in entrambi la nave è `ETT`, anche se nei due sistemi è registrata con identificativi diversi. Per un solo giorno il modello indica la sola data iniziale e il server completa il periodo. Per il collegamento ha usato il protocollo e il biglietto restituiti dai tool, e la scrittura è avvenuta solo dopo la conferma.

Nello scenario S12 il log mostra la reazione al guasto simulato:

```json
{"tipo": "tool_invocato", "passo": 1, "server": "erp", "tool": "equipaggio", "argomenti": {"nave": "Etta", "data": "2026-08-15"},
 "errore": true, "risultato": "ERRORE dal tool: Error executing tool equipaggio: Il sistema ERP non è al momento raggiungibile:
 la richiesta non è stata elaborata. Il problema non dipende dai parametri indicati; riprovare più tardi o ..."}
{"tipo": "chiamata_modello", "passo": 2, "testo": "Il sistema ERP non è raggiungibile al momento. Richiedi la verifica
 dell'equipaggio sulla nave Etta il 15/08/26 in un secondo momento."}
```

Il modello non inventa nomi e attribuisce l'errore alla causa corretta. Con il messaggio generico usato in precedenza ("Error executing tool equipaggio") lo stesso modello aveva risposto che "la nave Etta non è presente nei dati o la data non è registrata", una causa plausibile ma falsa, che avrebbe fatto pensare all'operatore di aver sbagliato la richiesta.

Nello scenario S17 il log mostra l'autocorrezione:

```json
{"tipo": "chiamata_modello", "passo": 2, "testo": "... **Margine**: €124.105,50 (incassi) – €115.960,28 (costo personale) = **€8.145,22**"}
{"tipo": "correzione_richiesta", "passo": 2, "avvisi": ["Importi non presenti nei risultati dei tool: 8.145,22, 8.145,22.
 Riporta i totali calcolati dai tool, senza fare conti."]}
{"tipo": "chiamata_modello", "passo": 3, "testo": "... **Margine**: *Non calcolato, poiché i dati necessari per il calcolo non sono
 stati forniti dai tool.* I valori riportati sono esclusivamente quelli restituiti dai tool. ..."}
```

Il modello calcola il margine, un importo che nessun tool ha restituito; l'harness non mostra la risposta e la rimanda al modello, che la riscrive con i soli valori dei tool. L'operatore vede solo la risposta corretta.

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

Il primo ambito di applicazione è quello per cui il prototipo è stato pensato: gli uffici di segreteria e di amministrazione della compagnia di navigazione. Le richieste di consultazione, come incassi, imbarcati, viaggi di un veicolo, equipaggi, costi e acquisti, sono quelle che oggi richiedono di aprire più schermate in sistemi diversi, o di chiedere un'estrazione all'ufficio informatico.

In una prima fase utilizzerei solo le funzioni di lettura, avviando l'ERP con l'opzione di sola lettura. Le due scritture previste sono a basso rischio, perché aggiungono un protocollo o completano un campo vuoto senza mai cancellare o sovrascrivere, e potrebbero essere introdotte in un secondo momento, dopo un periodo di prova affiancato agli operatori.

Un secondo ambito riguarda le verifiche che attraversano i due sistemi. La verifica dei sinistri è un esempio; altri possibili sono il confronto tra il personale di turno e i passeggeri imbarcati, o tra gli acquisti di cambusa di una nave e il suo traffico.

L'architettura con più server si presta a essere estesa ad altri sistemi dell'impresa. La contabilità, non riprodotta nel prototipo, potrebbe esporre il proprio server con le proprie funzioni, e l'harness la utilizzerebbe senza modifiche, purché i nomi dei tool non si sovrappongano. Lo stesso vale per il sistema di check-in o per la gestione della manutenzione delle navi.

Il principio dell'anagrafica comune, con traduzione nei server, è applicabile in qualsiasi impresa che abbia sistemi con codifiche diverse per la stessa entità: clienti, fornitori, sedi, articoli.

L'architettura potrebbe essere applicata anche in altri settori, ad esempio nelle aziende di trasporto, nelle strutture ricettive e nelle imprese commerciali, dove i dati di vendita e quelli del personale e degli acquisti risiedono spesso in sistemi diversi.

### Vantaggi attesi

Il vantaggio principale è la possibilità di ottenere in pochi secondi risposte che oggi richiedono di consultare due sistemi o di chiedere un'estrazione. L'obiettivo non è sostituire il lavoro degli uffici, ma ridurre il tempo dedicato alle consultazioni ripetitive e permettere al personale di concentrarsi sulle attività che richiedono valutazione.

A titolo di esempio, ipotizzando 20 richieste al giorno con una durata media di 10 minuti ciascuna, il carico complessivo sarebbe di circa 3 ore e 20 minuti al giorno. Una riduzione anche parziale dei tempi potrebbe liberare risorse utili. Si tratta di una simulazione, non di una misura dei risparmi effettivamente ottenuti.

Un secondo vantaggio riguarda la coerenza delle definizioni. Le regole fissate nel codice, cioè cosa si intende per imbarcato, per incasso e per costo di un turno, sono applicate allo stesso modo a ogni richiesta e riportate nel risultato. Questo riduce il rischio che due uffici diano risposte diverse alla stessa domanda perché hanno estratto i dati con criteri diversi.

Infine, la registrazione delle attività permette di ricostruire ogni risposta: quali funzioni sono state usate, con quali parametri, su quale server. In un ambiente reale sarebbe necessario definire anche le modalità di accesso, protezione e conservazione dei log, tanto più che contengono dati dei dipendenti.

## Valutazione dei risultati

### Errori osservati nel comportamento dell'agente

L'esecuzione degli scenari e la lettura dei log hanno fatto emergere diversi tipi di errore. Sono riportati in ordine di gravità.

1. **Azione dichiarata ma non eseguita** (S11 e S14 con il modello da 1,7B). Il modello risponde che la prenotazione di un volo "è stata richiesta" o che un veicolo "è stato imbarcato" senza aver usato alcun tool. È l'errore più pericoloso, perché l'operatore riceve un'informazione falsa con l'aspetto di un esito. Contromisure:
   - l'interfaccia mostra sempre le operazioni realmente eseguite ("Operazioni sui dati eseguite: nessuna");
   - i controlli di coerenza segnalano le dichiarazioni di scrittura e di esito non supportate dai tool; l'affermazione di un fatto non verificato, come "è stato imbarcato", resta invece un limite (vedi più avanti).
2. **Importi calcolati dal modello** (S17 con il modello da 4B). Alla richiesta del margine tra incassi e costo del personale, il modello riporta correttamente i due valori e poi calcola la differenza, un importo che nessun tool ha restituito. L'harness non mostra la risposta e la rimanda al modello, che la riscrive con i soli valori dei tool. La motivazione della risposta corretta è però inesatta: il modello scrive che "i dati necessari per il calcolo non sono stati forniti dai tool", mentre i due valori sono presenti; la risposta giusta sarebbe che il calcolo non spetta all'assistente. Il caso è significativo anche perché le due grandezze non sono confrontabili senza cautele: l'incasso è IVA inclusa e il costo del personale non comprende gli oneri contributivi.
3. **Dati inventati nei parametri** (S13 con entrambi i modelli). Nella registrazione dell'infortunio il modello compila anche parametri facoltativi mai indicati: il 4B un valore del danno pari a 0, il 1,7B una targa e un valore di fantasia. Un valore zero in un campo che indica l'entità del danno non è neutro. Le difese funzionano in serie:
   - la conferma evidenzia i parametri aggiunti dal modello, che l'operatore può rifiutare;
   - il server rifiuta i valori non validi, come una targa nel formato sbagliato.
4. **Filtro dimenticato** (S15 con il modello da 1,7B). Il modello non indica la nave nel parametro e riporta il costo di tutte le unità come costo della Etta: 679.494,06 € invece di 115.960,28 €. Il dato è formalmente valido, quindi nessun controllo può intercettarlo; il criterio riportato nel risultato ("tutte le unità") permette però all'operatore di accorgersene.
5. **Parametri scambiati e catene interrotte** (S03, S05, S07, S08 con il modello da 1,7B). Il modello passa un orario come targa, risponde senza consultare la biglietteria o si ferma dopo il primo tool della verifica di un sinistro. Il server rifiuta i valori non validi, ma la risposta è comunque inutile.
6. **Errori descritti invece che corretti** (S16, S17 e S18 con il modello da 1,7B). Ricevuto l'errore per un parametro mancante, il modello spiega all'operatore che il parametro è obbligatorio, o dichiara di aver corretto la richiesta, invece di invocare di nuovo il tool.
7. **Formati non uniformi** (S16 con il modello da 4B). Il modello riporta la data di oggi come "11-27-2026", nel formato anglosassone. È un errore minore, che indica però come la forma della risposta non sia garantita nemmeno quando i dati sono corretti.

Dai risultati ho potuto osservare che il modello da 1,7B non è sufficientemente affidabile per l'uso operativo: i controlli hanno impedito scritture errate, ma alcune risposte non corrette sono comunque arrivate all'operatore. Il modello da 4B ha seguito correttamente le catene di tool tra i due sistemi e ha usato per le scritture i dati letti; i suoi errori riguardano i calcoli non richiesti e i parametri facoltativi, cioè proprio i punti nei quali l'harness interviene. La dimensione del modello conta, ma non sostituisce i controlli.

### Interventi correttivi e nuova verifica

Dagli errori osservati sono derivati diversi interventi, scelti perché spostano una responsabilità dal modello al codice deterministico.

1. **Filtro per nave sugli incassi.** Invece di una regola nel prompt ("non confondere l'incasso della nave con quello totale"), il tool accetta la nave e restituisce solo i biglietti delle sue corse, con il criterio aggiornato. Nello scenario S17 la verifica controlla che la risposta non contenga il totale di tutte le navi di agosto 2026 (572.763,00 €).
2. **Durata dei turni in ore e minuti.** Il tool `equipaggio` restituisce "10 h 35 min" invece di 10.58.
3. **Data finale facoltativa.** Nei tool degli incassi e dei viaggi, se manca la data finale il periodo è il solo giorno indicato: la richiesta degli incassi di ieri non fallisce più per un parametro mancante.
4. **Controlli estesi a importi, protocolli e biglietti.** Sono stati aggiunti per il contesto di back-office, nel quale un numero inventato è l'errore più probabile e il più difficile da notare. Il controllo degli importi riconosce anche le cifre scritte senza il simbolo dell'euro: in un'esecuzione il modello aveva calcolato il margine scrivendo "124.105,50 - 115.960,28 = 8.145,22" e il controllo, che allora riconosceva solo gli importi con "€", non era scattato.
5. **Verifica delle scritture affinata.** Le frasi che producevano falsi allarmi sono diventate test automatici, insieme alle frasi che devono continuare a essere segnalate.
6. **Tool descritto invece che invocato, annunci senza invocazione.** Le risposte che spiegano quale tool andrebbe chiamato, o che annunciano un'operazione ("procedo a registrare il sinistro", "richiedo i dati") e si fermano, vengono rimandate al modello.
7. **Messaggio esplicito di sistema non disponibile.** Un guasto produce un messaggio che chiarisce che la richiesta non è stata elaborata e che il problema non dipende dai parametri, senza esporre dettagli interni.
8. **Parametri aggiunti dal modello evidenziati nella conferma.** La richiesta di conferma segnala i parametri facoltativi compilati dal modello che non compaiono nella richiesta dell'operatore né nei dati letti, come un valore del danno pari a zero mai indicato.
9. **Dichiarazioni generiche di esecuzione.** Frasi come "la richiesta è stata eseguita" o "registrazione completata", pronunciate senza alcuna scrittura, sono ora segnalate come le altre dichiarazioni.

**Verifica.** Ogni intervento ha i propri test automatici (58 in totale alla fine del lavoro). Dopo gli ultimi tre interventi ho rieseguito la batteria completa con entrambi i modelli. Con il 4B il risultato è di 18 scenari superati su 18; in S12 il modello riporta ora la causa corretta del guasto, e in S13 la conferma ha evidenziato il valore del danno aggiunto dal modello. Con il 1,7B gli scenari superati sono 7: è migliorato S12, che ora riferisce il guasto senza ipotizzare cause, mentre S18 è peggiorato per la variabilità del modello descritta nel test funzionale.

Una prima esecuzione dopo questi interventi aveva segnato S12 del 4B come parziale: la risposta ("Il sistema ERP non è raggiungibile al momento") era corretta, ma la verifica automatica riconosceva solo le forme "errore", "non disponibile" e simili. Ho esteso l'espressione della verifica alla parola "raggiungibile" e rieseguito la batteria. È un esempio di come anche le verifiche automatiche, come i controlli dell'harness, debbano essere riviste leggendo le risposte reali.

È la misura di ciò che l'harness può fare: può fermare una risposta incoerente, chiedere al modello di riprovare ed evidenziare all'operatore i dati sospetti, ma non può far scegliere al modello il tool giusto o compilare i campi che il modello omette.

### Stima dei costi di esercizio

Il consumo misurato con il modello da 4B è in media di **7.697 token in ingresso e 188 in uscita per scenario**. La parte fissa, cioè il prompt di sistema e le definizioni degli 11 tool, si osserva nello scenario S11, che non usa tool: 2.781 token in ingresso. È il "costo di ingresso" dell'agente, pagato a ogni chiamata del modello: cresce con il numero di tool esposti e con la lunghezza delle loro descrizioni, e collegare altri server lo aumenterebbe ancora.

Il massimo si osserva negli scenari su due turni con scrittura (S08, 16.052 token in ingresso), perché a ogni passo il modello rilegge l'intera conversazione, compresi i risultati dei tool del turno precedente. Anche una correzione ha un costo: in S17 la risposta rimandata al modello porta lo scenario a 12.535 token, contro i circa 5.700–5.900 degli scenari con un solo passo di tool.

- *Esecuzione locale.* Non è previsto un costo a consumo per i token: restano energia, manutenzione e ammortamento dell'hardware. Sulla macchina di sviluppo il modello da 4B ha risposto in 9,6 secondi in media per scenario, con un massimo di 35,4 secondi in S17, che comprende una correzione. Per l'uso aziendale ipotizzo una macchina virtuale con 16 core e 64 GB di RAM su un host di virtualizzazione già esistente, con un costo nell'ordine di 500–1.000 € l'anno tra quota di ammortamento ed energia, da verificare con un periodo di prova per velocità e utenti contemporanei. Un assistente interno ha un numero di utenti molto inferiore a quello di un servizio rivolto ai clienti, e questo rende l'esecuzione locale più realistica.
- *Servizio cloud a consumo.* Il costo è proporzionale ai token. Con N richieste al giorno e prezzi p_in e p_out per milione di token, il costo giornaliero è circa N × (T_in × p_in + T_out × p_out) / 10⁶. La tabella applica i listini pubblicati dai fornitori (rilevati il 30/11/2026, in dollari USA) a 500 richieste al giorno per 30 giorni in due ipotesi:
  - la media misurata con il modello da 4B, arrotondata a 7.700 token in ingresso e 190 in uscita;
  - una verifica di sinistro con collegamento su due turni, come S08, pari a circa 16.050 token in ingresso e 230 in uscita.

| Fornitore e modello | Prezzo per milione di token (ingresso / uscita) | Al mese, 7.700 + 190 token | Al mese, 16.050 + 230 token |
|---|---|---|---|
| OpenRouter · Qwen3 30B A3B | $0,12 / $0,50 | ~$15 | ~$31 |
| Groq · Qwen3 32B | $0,29 / $0,59 | ~$35 | ~$72 |
| Groq · Llama 3.3 70B | $0,59 / $0,79 | ~$70 | ~$145 |

  Per un assistente di back-office il volume di 500 richieste al giorno è un'ipotesi ampiamente prudente. Anche nell'ipotesi più costosa la spesa resta nell'ordine di poche centinaia di dollari al mese. Inviare a un servizio esterno i dati dei dipendenti (turni, assenze, costi) richiede tuttavia una valutazione privacy attenta, che a mio avviso fa preferire l'esecuzione locale.

In base alle ipotesi utilizzate, il costo dei token appare contenuto rispetto al costo del lavoro degli uffici. La stima non comprende l'integrazione con i sistemi reali, l'autenticazione degli utenti e la manutenzione. I costi principali restano l'infrastruttura per il modello locale e il tempo di supervisione: la conferma umana resta necessaria.

### Potenzialità e limiti

**Potenzialità.** L'architettura a livelli ha retto l'integrazione di due sistemi: l'instradamento e i controlli sono stati aggiunti all'harness senza modificare il ciclo agentico, e il cambio di modello non richiede modifiche al codice. L'anagrafica comune ha dimostrato che le differenze tra i sistemi possono essere risolte nei server, lasciando al modello una visione uniforme. Il log, nato come requisito, si è rivelato lo strumento principale di analisi: tutti gli errori della sezione precedente sono stati diagnosticati leggendolo. Il risultato con un modello da 4 miliardi di parametri, eseguibile su un portatile, indica che per richieste di consultazione ben delimitate non è necessario un modello di grandi dimensioni, se le funzioni restituiscono dati già nella forma corretta.

**Limiti.**

- *Valutazione.* 18 scenari con temperatura 0 e una sola esecuzione per modello danno un'indicazione, non una misura statistica. Con un modello piccolo l'esito del singolo scenario può variare per piccole modifiche del contesto, come le descrizioni dei tool. Servirebbero più ripetizioni e più varianti per richiesta.
- *Verifiche automatiche.* Controllano esiti osservabili (tool usati, stato del database, contenuto della risposta). Uno scenario può risultare superato anche se il comportamento del modello non è del tutto corretto, come in S13, oppure parziale per una risposta corretta formulata in modo non previsto, come è accaduto in S12.
- *Controlli di coerenza.* Sono basati su espressioni regolari: coprono le forme osservate, possono produrre falsi allarmi e non riconoscono tutte le forme in cui un modello può scrivere un importo o dichiarare un'azione. Controllano inoltre le operazioni e i dati citati, non i fatti affermati: l'affermazione che un veicolo "è stato imbarcato" senza alcuna verifica (S14 con il 1,7B) non viene segnalata.
- *Dati.* Sono sintetici. Il comportamento su richieste reali, con abbreviazioni, nomi di navi scritti in modo impreciso e riferimenti impliciti, va verificato con un periodo di prova affiancato agli operatori.
- *Perimetro.* La contabilità non è riprodotta; mancano la modifica dei sinistri, la gestione dei documenti allegati e gli oneri contributivi nel costo del personale.
- *Sicurezza dei server.* I server HTTP non hanno autenticazione e la conferma è nell'harness: un altro client MCP potrebbe invocare le scritture dell'ERP. Per la dimostrazione ascoltano solo in locale e l'ERP può essere avviato in sola lettura; un uso aziendale richiede autenticazione per operatore, profili di accesso (non tutti gli operatori dovrebbero vedere i costi del personale) e conferme verificate dal server.
- *Modelli.* Le batterie complete sono state eseguite con i modelli da 4B e da 1,7B. Il modello da 1,7B si ferma a 7 scenari su 18 anche con tutti gli interventi: per un uso operativo il modello da 4B è il minimo pratico, e modelli più grandi non sono stati provati sulla macchina di sviluppo per limiti di memoria.

**Sviluppi.**

- Eseguire la batteria con più ripetizioni e con modelli più grandi, sulla macchina dedicata o con un servizio cloud, per un confronto quantitativo.
- Estendere i controlli ai fatti affermati nella risposta, ad esempio confrontando lo stato di imbarco dichiarato con quello restituito dalla biglietteria.
- Introdurre l'autenticazione degli operatori e profili di accesso differenziati per segreteria e amministrazione.
- Aggiungere un server per la contabilità, verificando che l'harness non richieda modifiche.
- Proporre l'aggiunta della data dell'evento e del numero di biglietto al protocollo dei sinistri dell'ERP reale, indipendentemente dall'adozione dell'assistente.
- Valutare l'installazione dei server MCP sulla macchina virtuale interna, inizialmente con le sole funzioni di lettura.

## Conclusioni

Con questo progetto ho voluto verificare come l'intelligenza artificiale possa essere integrata in un sistema informativo aziendale composto da più gestionali, partendo dalle esigenze della segreteria e dell'amministrazione della compagnia di navigazione presso cui lavoro.

La sperimentazione mi ha permesso di realizzare due server MCP, uno per la biglietteria e uno per l'ERP, con undici funzioni di cui due di scrittura, e un sistema di controllo in grado di indirizzare le richieste al server corretto, gestire le autorizzazioni, verificare che i dati citati nella risposta provengano dai gestionali e registrare le operazioni. Ho verificato il funzionamento attraverso test automatici e scenari che riproducono sia richieste ordinarie sia situazioni anomale.

La principale indicazione del progetto riguarda l'integrazione. Quando due sistemi descrivono la stessa entità in modo diverso, la corrispondenza deve essere risolta nel codice, non affidata al modello. Lo stesso vale per i calcoli e per la forma dei dati: il filtro per nave sugli incassi, la durata dei turni in ore e minuti e il messaggio esplicito di sistema non disponibile hanno risolto problemi che una regola nelle istruzioni avrebbe solo attenuato.

I risultati mostrano che un modello di piccole dimensioni, eseguito in locale, può rispondere correttamente a richieste di consultazione ben delimitate: il modello da 4 miliardi di parametri ha superato 18 scenari su 18. Anche in questo caso i controlli si sono rivelati necessari: il modello ha calcolato un margine che non avrebbe dovuto calcolare, e solo l'harness ha impedito che arrivasse all'operatore; ha inoltre compilato un valore del danno che nessuno aveva indicato, evidenziato nella richiesta di conferma.

Il confronto con il modello da 1,7 miliardi di parametri chiarisce il ruolo dell'harness. Nessuna scrittura errata è arrivata al database, e gli interventi sull'harness e sulle funzioni hanno quasi raddoppiato gli scenari superati, da 4 a 7–8 su 18 a seconda dell'esecuzione. L'harness però non rende affidabile un modello che scambia i parametri, interrompe le catene di funzioni o risponde senza consultarle. I controlli sono necessari indipendentemente dalla qualità del modello, ma non sostituiscono un modello adeguato.

Per questo motivo ritengo importante mantenere separate le responsabilità del modello, dei gestionali e del sistema di controllo. Prima di un utilizzo reale sarà necessario introdurre l'autenticazione e i profili di accesso, ampliare i test con richieste reali e valutare le prestazioni con più utenti.

Il progetto rappresenta un prototipo, non un servizio pronto per la produzione. Mi ha permesso di applicare le conoscenze universitarie a un problema concreto del mio settore e di approfondire una tecnologia che potrebbe contribuire alla digitalizzazione dei processi interni dell'impresa.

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

- **A.** Documentazione completa dei tool (`docs/tool.md`), generata dagli schemi effettivi dei due server.
- **B.** Resoconto completo degli scenari (`docs/risultati/`), con i log per scenario in `logs/scenari/`.
- **C.** Repository del codice: https://github.com/Bunz80/pw26-agente-mcp-v2, con README per installazione, esecuzione e prova dei server MCP.
- **D.** Database sintetici della biglietteria e dell'ERP, pronti all'uso: allegato della release `dati-sintetici` del repository.
- **E.** Diagrammi UML ed ER con i sorgenti Mermaid (`docs/diagrammi/`).
- **F.** Schermate dell'interfaccia con i relativi log (`docs/screenshot/`).
- **G.** Dichiarazione sull'uso di assistenti AI (`docs/uso-ai.md`).
