CREATE TABLE IF NOT EXISTS recommendations (
	run_date DATE,
	batch_id TEXT,

    symbol TEXT,
    period TEXT,
    strong_buy INTEGER,
    buy INTEGER,
    hold INTEGER,
    sell INTEGER,
    strong_sell INTEGER,

	source TEXT,
	ingested_at TIMESTAMP,

    PRIMARY KEY(run_date, batch_id, symbol)
);

