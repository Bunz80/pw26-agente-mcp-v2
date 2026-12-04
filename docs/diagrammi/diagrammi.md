# Diagrammi UML ed ER

Sorgenti Mermaid (resi da GitHub). Le immagini per la relazione sono in questa cartella (`1-casi-uso.svg`, `2-classi.svg`,
`3-sequenza-sinistro.svg`, `4-er.svg`), generate con
`npx -y @mermaid-js/mermaid-cli@11.4.2 -i docs/diagrammi/diagrammi.md -o docs/diagrammi/d.svg -b white` e rinominate.

## 1. Casi d'uso

Attori: gli operatori di **segreteria** e di **amministrazione** (umani), il **modello linguistico** (attore secondario,
propone le azioni), la **biglietteria** e l'**ERP** (sistemi esterni all'assistente). Le due scritture includono sempre la
conferma dell'operatore.

```mermaid
flowchart LR
    SEG([👤 Segreteria])
    AMM([👤 Amministrazione])
    LLM([🤖 Modello linguistico])
    BIG[(Biglietteria)]
    ERP[(ERP)]

    subgraph Sistema["Assistente di back-office — harness + due server MCP"]
        UC1(Consultare un veicolo e i suoi viaggi)
        UC2(Contare gli imbarcati di una corsa)
        UC3(Cercare i sinistri)
        UC4(Verificare un sinistro sulla biglietteria)
        UC5(Registrare un sinistro)
        UC6(Collegare un biglietto a un sinistro)
        UC7(Consultare l'equipaggio di una nave)
        UC8(Analizzare gli incassi)
        UC9(Confrontare con l'anno precedente)
        UC10(Analizzare il costo del personale)
        UC11(Analizzare gli acquisti)
        UC12(Confermare o negare un'operazione)
        UC13(Chiedere chiarimenti)
    end

    SEG --- UC1 & UC2 & UC3 & UC4 & UC5 & UC6 & UC7
    AMM --- UC2 & UC8 & UC9 & UC10 & UC11
    UC4 -. include .-> UC3
    UC4 -. include .-> UC1
    UC6 -. estende .-> UC4
    UC5 -. include .-> UC12
    UC6 -. include .-> UC12
    UC9 -. estende .-> UC8
    UC13 -. estende .-> UC2
    UC12 --- SEG
    LLM --- Sistema
    Sistema --- BIG & ERP
```

## 2. Classi

Quattro livelli: **dominio** (regole di business dei due sistemi, nessuna dipendenza da MCP o dal modello),
**integrazione** (anagrafica comune delle navi), **server MCP** (espongono il dominio come tool con schema e annotazioni),
**harness** (ciclo agentico su più server, conferme, controlli di coerenza, log, fornitori del modello).

```mermaid
classDiagram
    direction LR

    namespace Integrazione {
        class Raccordo {
            +da_biglietteria(id_nave, giorno) VoceNave
            +da_unita_erp(id_unita) VoceNave
            +da_magazzino_erp(id) VoceNave
            +risolvi(testo, giorno) VoceNave
            +cerca_nel_testo(testo, giorno) VoceNave
        }
        class VoceNave {
            +codice
            +nome
            +biglietteria_id_nave
            +erp_id_unita
            +magazzini
            +valida_dal / valida_al
        }
    }

    namespace Dominio {
        class Biglietteria {
            +veicolo(targa)
            +viaggi_veicolo(targa, dal, al)
            +imbarcati_corsa(data, ora, partenza)
            +incassi(dal, al, raggruppa_per)
            +confronta_incassi(dal, al, anno)
        }
        class Erp {
            +cerca_sinistri(dal, al, targa, nave, stato)
            +registra_sinistro(...)
            +collega_biglietto(protocollo, biglietto)
            +equipaggio(nave, data)
            +costo_personale(dal, al, unita, raggruppa_per)
            +acquisti(dal, al, nave, raggruppa_per)
        }
        class ErroreDominio
    }

    namespace ServerMCP {
        class ServerBiglietteria {
            golfo-biglietteria
            5 tool di lettura
        }
        class ServerErp {
            golfo-erp
            4 tool di lettura
            2 tool di scrittura
        }
    }

    namespace Harness {
        class Agente {
            +server: dict~nome, Client~
            +instradamento: dict~tool, server~
            +scrittura: set
            +prepara()
            +esegui(richiesta) EsitoAgente
            -_esegui_tool(chiamata)
        }
        class FornitoreModello {
            <<interface>>
            +genera(messaggi, tools) RispostaModello
        }
        class OllamaFornitore
        class OpenAICompatibileFornitore
        class Registro {
            +scrivi(tipo, dati)
        }
        class EsitoAgente {
            +risposta
            +motivo_arresto
            +scritture
            +avvisi
            +token_ingresso / token_uscita
        }
    }

    Raccordo "1" o-- "*" VoceNave
    Biglietteria --> Raccordo
    Erp --> Raccordo
    Biglietteria ..> ErroreDominio
    Erp ..> ErroreDominio
    ServerBiglietteria --> Biglietteria
    ServerErp --> Erp
    Agente --> FornitoreModello
    Agente --> Registro
    Agente ..> EsitoAgente
    Agente ..> ServerBiglietteria : MCP
    Agente ..> ServerErp : MCP
    FornitoreModello <|.. OllamaFornitore
    FornitoreModello <|.. OpenAICompatibileFornitore
```

## 3. Sequenza: verifica di un sinistro e collegamento del biglietto

Il flusso attraversa i due sistemi: il sinistro è nell'ERP, il viaggio in biglietteria. La nave arriva ai due server con
nomi diversi ma entrambi restituiscono lo stesso codice comune. La scrittura passa dalla conferma dell'operatore, che
vede un riscontro preso dai dati letti, non dal testo del modello.

```mermaid
sequenceDiagram
    autonumber
    actor OP as Operatore (segreteria)
    participant H as Harness
    participant M as Modello
    participant E as Server ERP
    participant B as Server biglietteria

    OP->>H: "per il sinistro della targa AA123BB verifica se era a bordo"
    H->>M: richiesta + 11 tool
    M-->>H: cerca_sinistri(targa=AA123BB)
    H->>E: call_tool (instradato su golfo-erp)
    E-->>H: SN-2026-028, evento 2026-08-15, nave ETT Etta, biglietto assente
    H->>M: risultato
    M-->>H: viaggi_veicolo(AA123BB, 2026-08-15, 2026-08-15)
    H->>B: call_tool (instradato su golfo-biglietteria)
    B-->>H: GL26020016646, 08:10 Ischia→Pozzuoli, nave ETT Etta, imbarcato
    H->>M: risultato
    M-->>H: risposta finale
    H->>H: controlli di coerenza (protocolli, biglietti, orari, importi)
    H-->>OP: "Sì, era imbarcato: biglietto GL26020016646"
    OP->>H: "collega il biglietto al sinistro"
    H->>M: richiesta
    M-->>H: collega_biglietto_sinistro(SN-2026-028, GL26020016646)
    H->>OP: conferma? (sinistro e corsa dai dati letti)
    alt conferma concessa
        OP-->>H: sì
        H->>E: call_tool
        E-->>H: sinistro con biglietto
        H->>M: risultato
        M-->>H: "biglietto collegato"
        H-->>OP: risposta + operazioni eseguite
    else conferma negata
        OP-->>H: no
        H->>M: OPERAZIONE NON ESEGUITA
        M-->>H: "non ho collegato il biglietto"
        H-->>OP: risposta, nessuna operazione
    end
```

## 4. Schema ER (sottoinsieme usato dai tool)

Le due basi dati restano separate, come nei sistemi reali: il collegamento passa dall'anagrafica comune delle navi
(file CSV versionati, non tabelle di uno dei due sistemi) e dal numero di biglietto riportato nel sinistro.

```mermaid
erDiagram
    %% Biglietteria
    navi ||--o{ navi_configurazioni : ""
    navi_configurazioni ||--o{ corse : ""
    tratte ||--o{ corse : ""
    porti ||--o{ tratte : "partenza/arrivo"
    corse ||--o{ movimenti_biglietti_dettagli : ""
    movimenti_biglietti ||--|{ movimenti_biglietti_dettagli : ""
    movimenti_biglietti ||--o{ movimenti_biglietti_pagamenti : ""
    movimenti_biglietti |o--o| movimenti_biglietti : "storno (id_movimento_master)"
    biglietti ||--o{ movimenti_biglietti_dettagli : ""
    targhe |o--o{ movimenti_biglietti_dettagli : ""
    clienti |o--o{ movimenti_biglietti : ""
    tariffe ||--o{ movimenti_biglietti_dettagli : ""

    %% ERP
    work_units ||--o{ work_shifts : ""
    users ||--o{ agreements : ""
    agreements ||--o{ agreement_salaries : ""
    agreements ||--o{ work_shifts : ""
    qualifications ||--o{ agreements : ""
    work_codes ||--o{ work_shifts : ""
    protocol_settings ||--o{ protocols : ""
    warehouses ||--o{ orders : ""
    company_customers ||--o{ orders : ""
    orders ||--|{ order_details : ""

    %% Raccordo (CSV)
    RACCORDO_NAVI ||--|| navi : "biglietteria_id_nave"
    RACCORDO_NAVI ||--|| work_units : "erp_id_unita"
    RACCORDO_NAVI ||--o{ warehouses : "magazzini"
    protocols }o..o| movimenti_biglietti : "custom_fields.biglietto = numero"

    movimenti_biglietti {
        int id_movimento PK
        text numero "GL + anno + postazione + progressivo"
        text data
        int id_movimento_master FK
    }
    movimenti_biglietti_dettagli {
        int id_dettaglio PK
        int id_corsa FK
        int id_targa FK
        int quantita
        int checkin
        decimal prezzo
    }
    corse {
        int id_corsa PK
        text partenza_data
        text partenza_ora
    }
    protocols {
        int id PK
        text code "SN-anno-progressivo"
        json custom_fields "data_evento, targa, luogo, biglietto, stato"
        text created_at
    }
    work_shifts {
        int id PK
        text shift_date
        text time_start
        text time_end
        real time_duration
    }
    agreement_salaries {
        int id PK
        text type "base, overtime, night_shift, holiday_pay, meal_voucher"
        real amount
    }
    RACCORDO_NAVI {
        text codice PK
        text nome
        date valida_dal
        date valida_al
    }
```
