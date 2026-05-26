CREATE TABLE IF NOT EXISTS sales (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    doc_id TEXT,
    shop_num INTEGER,
    cash_num INTEGER,
    item TEXT,
    category TEXT,
    amount INTEGER,
    price REAL,
    discount REAL,
    load_date TEXT
);