-- ERP di Golfo Linee Marittime (v2): struttura ricalcata su un ERP aziendale reale (multi-azienda), limitata alle
-- tabelle e alle colonne usate dal prototipo. Differenze volute rispetto al riferimento:
-- - un'unica azienda: niente company_id;
-- - nel protocollo dei sinistri custom_fields contiene anche la data dell'evento e il numero di biglietto, che nel
--   riferimento mancano (proposta di miglioramento);
-- - agreement_salaries è valorizzata (nel riferimento è vuota) e i tipi hanno un significato fissato (vedi docs).
-- Nessun dato reale: tutte le righe sono sintetiche (vedi genera.py).

CREATE TABLE work_units (            -- unità lavorative: navi, biglietterie, uffici
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    code TEXT NOT NULL,
    description TEXT,
    parent_id INTEGER REFERENCES work_units (id),
    is_active INTEGER NOT NULL DEFAULT 1
);

CREATE TABLE qualifications (        -- mansioni
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    code TEXT,
    department TEXT                  -- JSON nel riferimento; qui un solo valore (es. coperta, macchina, hotel, biglietteria, amministrazione)
);

CREATE TABLE users (                 -- dipendenti (utenti dell'ERP); dati sintetici
    id INTEGER PRIMARY KEY,
    first_name TEXT NOT NULL,
    last_name TEXT NOT NULL,
    email TEXT,
    is_active INTEGER NOT NULL DEFAULT 1
);

CREATE TABLE agreements (            -- contratti
    id INTEGER PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users (id),
    qualification_id INTEGER NOT NULL REFERENCES qualifications (id),
    date_start TEXT NOT NULL,
    date_end TEXT,
    mode TEXT NOT NULL DEFAULT 'by_shift',            -- by_shift | by_hours
    threshold_daily_hours REAL NOT NULL DEFAULT 8,     -- oltre questa soglia le ore del turno sono straordinario
    weekly_hours_total REAL,
    is_part_time INTEGER NOT NULL DEFAULT 0,
    overtime_enabled INTEGER NOT NULL DEFAULT 1,
    created_at TEXT,
    deleted_at TEXT
);

CREATE TABLE agreement_work_units (  -- unità su cui il contratto può essere impiegato
    agreement_id INTEGER NOT NULL REFERENCES agreements (id),
    work_unit_id INTEGER NOT NULL REFERENCES work_units (id),
    PRIMARY KEY (agreement_id, work_unit_id)
);

CREATE TABLE agreement_salaries (    -- voci economiche del contratto
    id INTEGER PRIMARY KEY,
    agreement_id INTEGER NOT NULL REFERENCES agreements (id),
    type TEXT NOT NULL,              -- base €/h | overtime €/h | night_shift €/h in più | holiday_pay €/h in più | meal_voucher € per turno
    amount REAL NOT NULL,
    notes TEXT
);

CREATE TABLE work_codes (            -- causali dei turni
    id INTEGER PRIMARY KEY,
    code TEXT NOT NULL UNIQUE,
    name TEXT NOT NULL,
    category TEXT NOT NULL,          -- work | overtime | absence | leave
    type TEXT,                       -- regular | extra | rest | holiday | sick | permit ...
    is_paid INTEGER NOT NULL DEFAULT 1,
    is_overtime INTEGER NOT NULL DEFAULT 0,
    is_absence INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE work_shifts (           -- turni
    id INTEGER PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users (id),
    agreement_id INTEGER REFERENCES agreements (id),
    shift_date TEXT NOT NULL,
    work_unit_id INTEGER REFERENCES work_units (id),
    work_code_id INTEGER REFERENCES work_codes (id),
    time_start TEXT,
    time_end TEXT,                   -- se precede time_start il turno finisce il giorno dopo
    time_duration REAL,              -- ore decimali
    is_confirmed INTEGER NOT NULL DEFAULT 0,
    created_at TEXT,
    deleted_at TEXT
);

CREATE TABLE protocol_settings (
    id INTEGER PRIMARY KEY,
    section TEXT NOT NULL,           -- Segreteria | Legale | Sinistri | Verbali
    code TEXT,                       -- prefisso del numero (es. SN)
    index_type TEXT NOT NULL DEFAULT 'annual'   -- annual | continuous
);

CREATE TABLE sequential_numbers (    -- contatori della numerazione
    key TEXT NOT NULL,
    year INTEGER NOT NULL,
    last INTEGER NOT NULL,
    PRIMARY KEY (key, year)
);

CREATE TABLE protocols (
    id INTEGER PRIMARY KEY,
    section TEXT NOT NULL,
    code TEXT NOT NULL UNIQUE,       -- {prefisso}-{anno}-{progressivo a 3 cifre}, es. SN-2026-007
    progressive INTEGER NOT NULL,
    year INTEGER,
    protocol_setting_id INTEGER NOT NULL REFERENCES protocol_settings (id),
    tags TEXT,
    content TEXT,
    custom_fields TEXT,              -- JSON; per i Sinistri: utente, evento, data_evento, luogo, tipo, targa, biglietto, descrizione, valore, studio_legale, status, esito
    created_by TEXT,
    created_at TEXT NOT NULL,        -- data di protocollo
    updated_at TEXT,
    deleted_at TEXT
);

CREATE TABLE company_customers (     -- fornitori e clienti
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    type TEXT NOT NULL,              -- client | supplier
    vat TEXT,
    categories TEXT,
    is_active INTEGER NOT NULL DEFAULT 1
);

CREATE TABLE warehouses (            -- magazzini: uno o più per nave, più i depositi di terra
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    code TEXT NOT NULL,
    work_unit_id INTEGER REFERENCES work_units (id),   -- collegamento formale alla nave, non sempre valorizzato
    is_active INTEGER NOT NULL DEFAULT 1
);

CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    company_customer_id INTEGER NOT NULL REFERENCES company_customers (id),
    year INTEGER NOT NULL,
    type TEXT NOT NULL DEFAULT 'purchase',   -- sale | purchase
    number INTEGER NOT NULL,
    order_at TEXT NOT NULL,
    status TEXT NOT NULL,            -- draft | approved | sent_to_supplier | partially_received | delivered | completed | cancelled ...
    warehouse_id INTEGER REFERENCES warehouses (id),
    subtotal_taxable REAL NOT NULL DEFAULT 0,
    subtotal_vat REAL NOT NULL DEFAULT 0,
    total_payable REAL NOT NULL DEFAULT 0,
    note TEXT,
    created_at TEXT,
    deleted_at TEXT
);

CREATE TABLE order_details (
    id INTEGER PRIMARY KEY,
    order_id INTEGER NOT NULL REFERENCES orders (id),
    type TEXT NOT NULL DEFAULT 'product',    -- product | description | divider
    name TEXT NOT NULL,
    code_supplier TEXT,
    quantity REAL NOT NULL,
    quantity_received REAL NOT NULL DEFAULT 0,
    unit TEXT,
    price_unit REAL NOT NULL,
    tax REAL NOT NULL,               -- aliquota IVA %
    line_taxable REAL NOT NULL,
    line_vat REAL NOT NULL,
    line_total REAL NOT NULL
);

CREATE INDEX idx_shifts_unit_date ON work_shifts (work_unit_id, shift_date);
CREATE INDEX idx_shifts_date ON work_shifts (shift_date);
CREATE INDEX idx_protocols_section ON protocols (section, created_at);
CREATE INDEX idx_orders_warehouse ON orders (warehouse_id, order_at);
CREATE INDEX idx_order_details_order ON order_details (order_id);
