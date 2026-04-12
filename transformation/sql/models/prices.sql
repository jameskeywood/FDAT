INSERT INTO prices
SELECT
	run_date,
	dataset_id,

    symbol,
    Date AS timestamp,
    Open AS open,
    High AS high,
    Low AS low,
    Close AS close,
    Volume AS volume,

    source,
    ingested_at

FROM read_parquet('data/raw/prices/run_date={{ run_date }}/*/{{ dataset_id }}.parquet');
