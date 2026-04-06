CREATE TABLE IF NOT EXISTS market_prices (
    date TEXT NOT NULL,
    ticker TEXT NOT NULL,
    open REAL,
    high REAL,
    low REAL,
    close REAL,
    volume REAL,
    daily_return REAL,
    ma_5 REAL,
    batch_id TEXT,
    ingestion_time TEXT,
    PRIMARY KEY(date, ticker)
);

CREATE TABLE IF NOT EXISTS pipeline_run (
    batch_id TEXT PRIMARY KEY,
    run_time TEXT,
    ticker TEXT,
    row_count INTEGER,
    status TEXT
);