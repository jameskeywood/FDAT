CREATE TABLE IF NOT EXISTS prices (
	run_date DATE,
	batch_id TEXT,

    symbol TEXT,
    date TIMESTAMP,
    open DOUBLE,
    high DOUBLE,
    low DOUBLE,
    close DOUBLE,
    volume DOUBLE,

	source TEXT,
	ingested_at TIMESTAMP,

    PRIMARY KEY(date, batch_id, symbol)
);

