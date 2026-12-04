# Documentazione dei tool MCP

Generata da `pw26.mcp_server.documenta` sugli schemi effettivi dei due server, con data di riferimento 2026-11-27 12:00.

| Tool | Server | Tipo | Descrizione |
|---|---|---|---|
| `veicolo` | golfo-biglietteria | lettura | Categoria, tariffa e cliente di un veicolo dall'archivio targhe, con il numero di viaggi. |
| `viaggi_veicolo` | golfo-biglietteria | lettura | Corse di un veicolo in un periodo (senza al: un solo giorno): data, ora, tratta, nave, numero di biglietto, imbarcato sì/no. |
| `imbarcati_corsa` | golfo-biglietteria | lettura | Persone e veicoli per categoria imbarcati su una corsa (data e ora di partenza; porto se più corse alla stessa ora). |
| `incassi` | golfo-biglietteria | lettura | Incassi della biglietteria in un periodo (senza al: un solo giorno), IVA inclusa, al netto degli annullamenti; nave e dettaglio facoltativi. |
| `confronta_incassi` | golfo-biglietteria | lettura | Confronta gli incassi di un periodo (senza al: un solo giorno) con le stesse date di un altro anno (default: l'anno precedente). |
| `cerca_sinistri` | golfo-erp | lettura | Sinistri protocollati o avvenuti in un periodo, oppure per targa, nave o stato. |
| `equipaggio` | golfo-erp | lettura | Equipaggio di turno su una nave in una data: mansione, dipendente, orario; assenti a parte. |
| `costo_personale` | golfo-erp | lettura | Costo del personale dai turni e dai contratti (ore ordinarie, straordinarie, notturne, buoni pasto) per nave o ufficio. |
| `acquisti` | golfo-erp | lettura | Ordini di acquisto in un periodo, per nave facoltativa, con totali per fornitore, categoria, nave o mese. |
| `registra_sinistro` | golfo-erp | scrittura | Protocolla un nuovo sinistro (tipo: Autovettura, Autocarro, Moto, Bus, Infortunio); il numero lo assegna il sistema. |
| `collega_biglietto_sinistro` | golfo-erp | scrittura | Collega il numero di biglietto a un sinistro che non lo ha (non sostituisce un biglietto già presente). |

## `veicolo` (golfo-biglietteria)

Categoria, tariffa e cliente di un veicolo dall'archivio targhe, con il numero di viaggi.

**Effetti sui dati:** Nessuno (sola lettura).

**Schema di ingresso**

```json
{
  "type": "object",
  "properties": {
    "targa": {
      "title": "Targa",
      "type": "string"
    }
  },
  "required": [
    "targa"
  ],
  "title": "veicoloArguments"
}
```

**Schema di uscita**

```json
{
  "properties": {
    "targa": {
      "title": "Targa",
      "type": "string"
    },
    "modello": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Modello"
    },
    "categoria": {
      "title": "Categoria",
      "type": "string"
    },
    "biglietto": {
      "title": "Biglietto",
      "type": "string"
    },
    "tariffa": {
      "title": "Tariffa",
      "type": "string"
    },
    "residente": {
      "title": "Residente",
      "type": "boolean"
    },
    "lunghezza_m": {
      "anyOf": [
        {
          "type": "number"
        },
        {
          "type": "null"
…
```

**Esempio di invocazione**

```json
{"targa": "BB333FF"}
```

**Risposta (estratto)**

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

## `viaggi_veicolo` (golfo-biglietteria)

Corse di un veicolo in un periodo (senza al: un solo giorno): data, ora, tratta, nave, numero di biglietto, imbarcato sì/no.

**Effetti sui dati:** Nessuno (sola lettura).

**Schema di ingresso**

```json
{
  "type": "object",
  "properties": {
    "targa": {
      "title": "Targa",
      "type": "string"
    },
    "dal": {
      "title": "Dal",
      "type": "string"
    },
    "al": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "title": "Al"
    }
  },
  "required": [
    "targa",
    "dal"
  ],
  "title": "viaggi_veicoloArguments"
}
```

**Schema di uscita**

```json
{
  "$defs": {
    "CorsaInfo": {
      "properties": {
        "id_corsa": {
          "title": "Id Corsa",
          "type": "integer"
        },
        "data": {
          "title": "Data",
          "type": "string"
        },
        "ora": {
          "title": "Ora",
          "type": "string"
        },
        "partenza": {
          "title": "Partenza",
          "type": "string"
        },
        "arrivo": {
          "title": "Arrivo",
          "type": "string"
        },
        "nave": {
          "anyOf": [
            {
              "$ref": "#/$defs/Nave"
            },
            {
              "type": "null"
            }
          ]
        },
        "partita": {
          "title": "Partita",
          "type": "boolean"
        }
      },
      "required": [
…
```

**Esempio di invocazione**

```json
{"targa": "AA123BB", "dal": "2026-08-01", "al": "2026-08-31"}
```

**Risposta (estratto)**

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
          "codice": "ETT",
          "nome": "Etta"
        },
        "partita": true
      },
      "numero_biglietto": "GL26020016646",
      "imbarcato": true,
      "annullato": false,
      "prezzo": 54.5
    },
    {
      "corsa": {
…
```

## `imbarcati_corsa` (golfo-biglietteria)

Persone e veicoli per categoria imbarcati su una corsa (data e ora di partenza; porto se più corse alla stessa ora).

**Effetti sui dati:** Nessuno (sola lettura).

**Schema di ingresso**

```json
{
  "type": "object",
  "properties": {
    "data": {
      "title": "Data",
      "type": "string"
    },
    "ora": {
      "title": "Ora",
      "type": "string"
    },
    "partenza": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "title": "Partenza"
    }
  },
  "required": [
    "data",
    "ora"
  ],
  "title": "imbarcati_corsaArguments"
}
```

**Schema di uscita**

```json
{
  "$defs": {
    "ConteggioVeicoli": {
      "properties": {
        "categoria": {
          "title": "Categoria",
          "type": "string"
        },
        "imbarcati": {
          "title": "Imbarcati",
          "type": "integer"
        },
        "venduti": {
          "title": "Venduti",
          "type": "integer"
        }
      },
      "required": [
        "categoria",
        "imbarcati",
        "venduti"
      ],
      "title": "ConteggioVeicoli",
      "type": "object"
    },
    "CorsaInfo": {
      "properties": {
        "id_corsa": {
          "title": "Id Corsa",
          "type": "integer"
        },
        "data": {
          "title": "Data",
          "type": "string"
        },
        "ora": {
          "title": "Ora",
          "type": "string"
        },
        "partenza": {
…
```

**Esempio di invocazione**

```json
{"data": "2026-08-15", "ora": "08:10"}
```

**Risposta (estratto)**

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
  "persone_imbarcate": 16,
  "persone_vendute": 16,
  "veicoli": [
    {
      "categoria": "auto",
      "imbarcati": 1,
      "venduti": 1
    }
  ],
  "nota": "Imbarcati = biglietti con check-in eseguito; venduti = biglietti validi non annullati. Le persone comprendono i conducenti, non l'equipaggio."
}
```

## `incassi` (golfo-biglietteria)

Incassi della biglietteria in un periodo (senza al: un solo giorno), IVA inclusa, al netto degli annullamenti; nave e dettaglio facoltativi.

**Effetti sui dati:** Nessuno (sola lettura).

**Schema di ingresso**

```json
{
  "type": "object",
  "properties": {
    "dal": {
      "title": "Dal",
      "type": "string"
    },
    "al": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "title": "Al"
    },
    "nave": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "title": "Nave"
    },
    "raggruppa_per": {
      "anyOf": [
        {
          "enum": [
            "giorno",
            "mese",
            "tratta",
            "nave",
            "categoria",
            "modalita"
          ],
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "title": "Raggruppa Per"
    }
  },
  "required": [
    "dal"
  ],
  "title": "incassiArguments"
}
```

**Schema di uscita**

```json
{
  "$defs": {
    "Nave": {
      "properties": {
        "codice": {
          "title": "Codice",
          "type": "string"
        },
        "nome": {
          "title": "Nome",
          "type": "string"
        }
      },
      "required": [
        "codice",
        "nome"
      ],
      "title": "Nave",
      "type": "object"
    },
    "VoceIncasso": {
      "properties": {
        "voce": {
          "title": "Voce",
          "type": "string"
        },
        "totale": {
          "title": "Totale",
          "type": "number"
        },
        "imponibile": {
          "title": "Imponibile",
          "type": "number"
        }
      },
      "required": [
        "voce",
        "totale",
        "imponibile"
      ],
…
```

**Esempio di invocazione**

```json
{"dal": "2026-11-26", "al": "2026-11-26", "raggruppa_per": "modalita"}
```

**Risposta (estratto)**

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
      "totale": 3256.0,
      "imponibile": 2891.6
    },
    {
      "voce": "Carta di credito",
      "totale": 3098.5,
      "imponibile": 2809.02
    },
    {
      "voce": "Saldo agenzia",
      "totale": 799.0,
      "imponibile": 709.46
…
```

## `confronta_incassi` (golfo-biglietteria)

Confronta gli incassi di un periodo (senza al: un solo giorno) con le stesse date di un altro anno (default: l'anno precedente).

**Effetti sui dati:** Nessuno (sola lettura).

**Schema di ingresso**

```json
{
  "type": "object",
  "properties": {
    "dal": {
      "title": "Dal",
      "type": "string"
    },
    "al": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "title": "Al"
    },
    "anno_confronto": {
      "anyOf": [
        {
          "type": "integer"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "title": "Anno Confronto"
    }
  },
  "required": [
    "dal"
  ],
  "title": "confronta_incassiArguments"
}
```

**Schema di uscita**

```json
{
  "$defs": {
    "Incassi": {
      "properties": {
        "dal": {
          "title": "Dal",
          "type": "string"
        },
        "al": {
          "title": "Al",
          "type": "string"
        },
        "nave": {
          "anyOf": [
            {
              "$ref": "#/$defs/Nave"
            },
            {
              "type": "null"
            }
          ],
          "default": null
        },
        "criterio": {
          "title": "Criterio",
          "type": "string"
        },
        "totale": {
          "title": "Totale",
          "type": "number"
        },
        "imponibile": {
          "title": "Imponibile",
          "type": "number"
        },
        "iva": {
          "title": "Iva",
          "type": "number"
        },
        "vendite": {
…
```

**Esempio di invocazione**

```json
{"dal": "2026-11-26", "al": "2026-11-26"}
```

**Risposta (estratto)**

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
  "confronto": {
    "dal": "2025-11-26",
    "al": "2025-11-26",
    "nave": null,
    "criterio": "Pagamenti per data di vendita, IVA inclusa, al netto degli annullamenti registrati nel periodo.",
    "totale": 9528.0,
    "imponibile": 8568.73,
    "iva": 959.27,
    "vendite": 241,
    "annullamenti": 4,
    "dettaglio": []
  },
…
```

## `cerca_sinistri` (golfo-erp)

Sinistri protocollati o avvenuti in un periodo, oppure per targa, nave o stato.

**Effetti sui dati:** Nessuno (sola lettura).

**Schema di ingresso**

```json
{
  "type": "object",
  "properties": {
    "dal": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "title": "Dal"
    },
    "al": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "title": "Al"
    },
    "targa": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "title": "Targa"
    },
    "nave": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "title": "Nave"
    },
    "stato": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "title": "Stato"
    }
  },
  "title": "cerca_sinistriArguments"
}
```

**Schema di uscita**

```json
{
  "$defs": {
    "Nave": {
      "properties": {
        "codice": {
          "title": "Codice",
          "type": "string"
        },
        "nome": {
          "title": "Nome",
          "type": "string"
        }
      },
      "required": [
        "codice",
        "nome"
      ],
      "title": "Nave",
      "type": "object"
    },
    "Sinistro": {
      "properties": {
        "protocollo": {
          "title": "Protocollo",
          "type": "string"
        },
        "data_protocollo": {
          "title": "Data Protocollo",
          "type": "string"
        },
        "data_evento": {
          "anyOf": [
            {
              "type": "string"
            },
            {
              "type": "null"
            }
          ],
          "title": "Data Evento"
…
```

**Esempio di invocazione**

```json
{"dal": "2026-08-15", "al": "2026-08-15"}
```

**Risposta (estratto)**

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
      "evento": "Danno alla carrozzeria durante l'imbarco",
      "targa": "AA123BB",
      "biglietto": null,
      "utente": "Ermanno Corcos",
      "valore": 2170.0,
      "stato": "aperto",
      "esito": null,
      "studio_legale": null
    }
  ]
}
```

## `equipaggio` (golfo-erp)

Equipaggio di turno su una nave in una data: mansione, dipendente, orario; assenti a parte.

**Effetti sui dati:** Nessuno (sola lettura).

**Schema di ingresso**

```json
{
  "type": "object",
  "properties": {
    "nave": {
      "title": "Nave",
      "type": "string"
    },
    "data": {
      "title": "Data",
      "type": "string"
    }
  },
  "required": [
    "nave",
    "data"
  ],
  "title": "equipaggioArguments"
}
```

**Schema di uscita**

```json
{
  "$defs": {
    "Nave": {
      "properties": {
        "codice": {
          "title": "Codice",
          "type": "string"
        },
        "nome": {
          "title": "Nome",
          "type": "string"
        }
      },
      "required": [
        "codice",
        "nome"
      ],
      "title": "Nave",
      "type": "object"
    },
    "Turno": {
      "properties": {
        "mansione": {
          "title": "Mansione",
          "type": "string"
        },
        "dipendente": {
          "title": "Dipendente",
          "type": "string"
        },
        "inizio": {
          "anyOf": [
            {
              "type": "string"
            },
            {
              "type": "null"
            }
          ],
          "title": "Inizio"
…
```

**Esempio di invocazione**

```json
{"nave": "Etta", "data": "2026-08-15"}
```

**Risposta (estratto)**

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
      "causale": "FES"
    },
    {
      "mansione": "Primo ufficiale",
      "dipendente": "Antonio Bonolis",
      "inizio": "07:25",
      "fine": "18:00",
      "durata": "10 h 35 min",
      "causale": "FES"
    },
    {
      "mansione": "Direttore di macchina",
…
```

## `costo_personale` (golfo-erp)

Costo del personale dai turni e dai contratti (ore ordinarie, straordinarie, notturne, buoni pasto) per nave o ufficio.

**Effetti sui dati:** Nessuno (sola lettura).

**Schema di ingresso**

```json
{
  "type": "object",
  "properties": {
    "dal": {
      "title": "Dal",
      "type": "string"
    },
    "al": {
      "title": "Al",
      "type": "string"
    },
    "unita": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "title": "Unita"
    },
    "raggruppa_per": {
      "default": "unita",
      "enum": [
        "unita",
        "mansione",
        "mese"
      ],
      "title": "Raggruppa Per",
      "type": "string"
    }
  },
  "required": [
    "dal",
    "al"
  ],
  "title": "costo_personaleArguments"
}
```

**Schema di uscita**

```json
{
  "$defs": {
    "VoceCosto": {
      "properties": {
        "voce": {
          "title": "Voce",
          "type": "string"
        },
        "turni": {
          "title": "Turni",
          "type": "integer"
        },
        "ore_ordinarie": {
          "title": "Ore Ordinarie",
          "type": "number"
        },
        "ore_straordinarie": {
          "title": "Ore Straordinarie",
          "type": "number"
        },
        "ore_notturne": {
          "title": "Ore Notturne",
          "type": "number"
        },
        "buoni_pasto": {
          "title": "Buoni Pasto",
          "type": "integer"
        },
        "costo": {
          "title": "Costo",
          "type": "number"
        }
      },
      "required": [
        "voce",
        "turni",
        "ore_ordinarie",
        "ore_straordinarie",
        "ore_notturne",
        "buoni_pasto",
…
```

**Esempio di invocazione**

```json
{"dal": "2026-08-01", "al": "2026-08-31", "unita": "Etta", "raggruppa_per": "mansione"}
```

**Risposta (estratto)**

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
      "ore_notturne": 158.49,
      "buoni_pasto": 177,
      "costo": 26600.57
    },
    {
      "voce": "Comandante",
      "turni": 59,
      "ore_ordinarie": 422.16,
      "ore_straordinarie": 2.58,
      "ore_notturne": 52.83,
      "buoni_pasto": 59,
      "costo": 19980.4
…
```

## `acquisti` (golfo-erp)

Ordini di acquisto in un periodo, per nave facoltativa, con totali per fornitore, categoria, nave o mese.

**Effetti sui dati:** Nessuno (sola lettura).

**Schema di ingresso**

```json
{
  "type": "object",
  "properties": {
    "dal": {
      "title": "Dal",
      "type": "string"
    },
    "al": {
      "title": "Al",
      "type": "string"
    },
    "nave": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "title": "Nave"
    },
    "raggruppa_per": {
      "default": "fornitore",
      "enum": [
        "nave",
        "fornitore",
        "categoria",
        "mese"
      ],
      "title": "Raggruppa Per",
      "type": "string"
    }
  },
  "required": [
    "dal",
    "al"
  ],
  "title": "acquistiArguments"
}
```

**Schema di uscita**

```json
{
  "$defs": {
    "Nave": {
      "properties": {
        "codice": {
          "title": "Codice",
          "type": "string"
        },
        "nome": {
          "title": "Nome",
          "type": "string"
        }
      },
      "required": [
        "codice",
        "nome"
      ],
      "title": "Nave",
      "type": "object"
    },
    "VoceAcquisto": {
      "properties": {
        "voce": {
          "title": "Voce",
          "type": "string"
        },
        "ordini": {
          "title": "Ordini",
          "type": "integer"
        },
        "imponibile": {
          "title": "Imponibile",
          "type": "number"
        }
      },
      "required": [
        "voce",
        "ordini",
        "imponibile"
      ],
…
```

**Esempio di invocazione**

```json
{"dal": "2026-01-01", "al": "2026-11-27", "nave": "Michela", "raggruppa_per": "categoria"}
```

**Risposta (estratto)**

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
    {
      "voce": "ricambi",
      "ordini": 7,
      "imponibile": 15367.52
    },
    {
      "voce": "consumo",
      "ordini": 5,
      "imponibile": 4213.58
    },
    {
      "voce": "pulizia",
…
```

## `registra_sinistro` (golfo-erp)

Protocolla un nuovo sinistro (tipo: Autovettura, Autocarro, Moto, Bus, Infortunio); il numero lo assegna il sistema.

**Effetti sui dati:** Inserisce un protocollo nella sezione Sinistri. Il numero (`SN-{anno}-{progressivo}`) è assegnato dal sistema incrementando `sequential_numbers` nella stessa transazione (`BEGIN IMMEDIATE`), quindi due registrazioni concorrenti non ricevono lo stesso numero. Stato iniziale `aperto`, `created_by` = `assistente`. Rifiutata se esiste già un sinistro per la stessa targa e data dell'evento, se la nave non è nell'anagrafica comune o se la data è futura.

**Schema di ingresso**

```json
{
  "type": "object",
  "properties": {
    "data_evento": {
      "title": "Data Evento",
      "type": "string"
    },
    "nave": {
      "title": "Nave",
      "type": "string"
    },
    "tipo": {
      "title": "Tipo",
      "type": "string"
    },
    "evento": {
      "title": "Evento",
      "type": "string"
    },
    "utente": {
      "title": "Utente",
      "type": "string"
    },
    "targa": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "title": "Targa"
    },
    "biglietto": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "title": "Biglietto"
    },
    "luogo": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "title": "Luogo"
    },
    "descrizione": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "title": "Descrizione"
    },
    "valore": {
      "anyOf": [
        {
          "type": "number"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "title": "Valore"
    }
  },
  "required": [
    "data_evento",
    "nave",
    "tipo",
    "evento",
    "utente"
  ],
  "title": "registra_sinistroArguments"
}
```

**Schema di uscita**

```json
{
  "$defs": {
    "Nave": {
      "properties": {
        "codice": {
          "title": "Codice",
          "type": "string"
        },
        "nome": {
          "title": "Nome",
          "type": "string"
        }
      },
      "required": [
        "codice",
        "nome"
      ],
      "title": "Nave",
      "type": "object"
    }
  },
  "properties": {
    "protocollo": {
      "title": "Protocollo",
      "type": "string"
    },
    "data_protocollo": {
      "title": "Data Protocollo",
      "type": "string"
    },
    "data_evento": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Data Evento"
…
```

**Esempio di invocazione**

```json
{"data_evento": "2026-11-20", "nave": "Luisa", "tipo": "Infortunio", "evento": "Caduta sulla scala passeggeri", "utente": "Anna Bianchi", "luogo": "scala passeggeri"}
```

_Tool di scrittura: nell'harness viene eseguito solo dopo conferma esplicita dell'operatore (human-in-the-loop)._

## `collega_biglietto_sinistro` (golfo-erp)

Collega il numero di biglietto a un sinistro che non lo ha (non sostituisce un biglietto già presente).

**Effetti sui dati:** Valorizza il campo `biglietto` del sinistro (in `custom_fields`). Non sovrascrive: se il sinistro ha già un biglietto diverso la richiesta è rifiutata, se ha già lo stesso biglietto non cambia nulla. Il numero deve avere il formato dei biglietti (`GL` + 11 cifre).

**Schema di ingresso**

```json
{
  "type": "object",
  "properties": {
    "protocollo": {
      "title": "Protocollo",
      "type": "string"
    },
    "biglietto": {
      "title": "Biglietto",
      "type": "string"
    }
  },
  "required": [
    "protocollo",
    "biglietto"
  ],
  "title": "collega_biglietto_sinistroArguments"
}
```

**Schema di uscita**

```json
{
  "$defs": {
    "Nave": {
      "properties": {
        "codice": {
          "title": "Codice",
          "type": "string"
        },
        "nome": {
          "title": "Nome",
          "type": "string"
        }
      },
      "required": [
        "codice",
        "nome"
      ],
      "title": "Nave",
      "type": "object"
    }
  },
  "properties": {
    "protocollo": {
      "title": "Protocollo",
      "type": "string"
    },
    "data_protocollo": {
      "title": "Data Protocollo",
      "type": "string"
    },
    "data_evento": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Data Evento"
…
```

**Esempio di invocazione**

```json
{"protocollo": "SN-2026-028", "biglietto": "GL26020016646"}
```

_Tool di scrittura: nell'harness viene eseguito solo dopo conferma esplicita dell'operatore (human-in-the-loop)._
