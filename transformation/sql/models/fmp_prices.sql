INSERT INTO prices
SELECT
	run_date,
	dataset_id,

    symbol,
    date,
    open,
    high,
    low,
    close,
    volume,

    source,
    ingested_at

FROM read_parquet('data/raw/prices/run_date={{ run_date }}/*/{{ dataset_id }}.parquet');
