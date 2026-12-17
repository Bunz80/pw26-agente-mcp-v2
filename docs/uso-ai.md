# Dichiarazione sull'uso di assistenti AI

La traccia del PW 26 richiede di indicare l'eventuale utilizzo di assistenti AI per la programmazione e per la scrittura
dell'elaborato.

**Strumento:** Claude Code (Anthropic), assistente di programmazione a riga di comando.

## Programmazione

| Attività | Ruolo dell'assistente | Ruolo dello studente |
|---|---|---|
| Scelta del processo, perimetro e architettura | Proposte e analisi critica delle alternative | Decisione, vincoli (uffici interni come utenti, due sistemi separati, struttura derivata da gestionali reali, dati sintetici, modello locale) |
| Domande degli uffici e regole di calcolo | Traduzione delle regole in codice e in test | Elenco delle domande tipiche di segreteria e amministrazione, definizioni di imbarcato, incasso, costo del turno, numerazione dei protocolli |
| Schemi e dati sintetici | Traduzione degli schemi in SQLite, generatori con Faker | Requisiti, corrispondenza delle navi tra i due sistemi, verifica della plausibilità dei dati rispetto al dominio |
| Server MCP, harness, scenari | Prima stesura del codice e dei test | Revisione, esecuzione, verifica dei risultati, richiesta di correzioni |
| Diagnosi dei problemi | Analisi dei log e proposte di correzione | Validazione delle correzioni sui log e sui test |

Il ciclo agentico non usa framework che forniscano il ciclo già pronto: è scritto nel progetto (`src/pw26/harness/agente.py`).

## Scrittura dell'elaborato

L'assistente ha preparato una bozza strutturata secondo il template ufficiale (`docs/relazione/PW26_relazione.md`), basata
sul codice, sui log e sui risultati reali degli scenari. Lo studente ha fornito le informazioni sul contesto aziendale,
sui sistemi informativi, sul lavoro degli uffici e sul percorso di studio, ha rivisto e rielaborato il testo e ha
verificato ogni dato numerico. Per la revisione linguistica e stilistica del testo finale sono stati utilizzati anche assistenti di
intelligenza artificiale; i contenuti della versione finale sono stati verificati sul codice e sui risultati delle prove.

## Verifiche

Ogni affermazione quantitativa della relazione (token, tempi, esiti, importi) proviene dai file in `docs/risultati/` e
`logs/scenari/`, generati dall'esecuzione reale degli scenari, o dalle basi dati sintetiche, e non da stime
dell'assistente. Le basi dati reali dei gestionali di riferimento sono state consultate solo per ricavarne la struttura;
nessun dato reale è presente nel repository.
