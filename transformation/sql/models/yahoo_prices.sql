INSERT INTO prices
SELECT
	run_date,
	dataset_id,

    symbol,
    Date as date,
    Open as open,
    High as high,
    Low as low,
    Close as close,
    Volume as volume,

    source,
    ingested_at

FROM read_parquet('data/raw/prices/run_date={{ run_date }}/*/{{ dataset_id }}.parquet');
