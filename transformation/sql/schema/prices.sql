CREATE TABLE IF NOT EXISTS prices (
	run_date DATE,
	batch_id TEXT,

    symbol TEXT,
    timestamp TIMESTAMP,
    open DOUBLE,
    high DOUBLE,
    low DOUBLE,
    close DOUBLE,
    volume DOUBLE,

	source TEXT,
	ingested_at TIMESTAMP,

    PRIMARY KEY(timestamp, batch_id, symbol)
);

