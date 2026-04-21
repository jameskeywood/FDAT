INSERT INTO recommendations
SELECT
	run_date,
	dataset_id,

    symbol,
	date,
    strongBuy as strong_buy,
    buy,
    hold,
    sell,
    strongSell as strong_sell,

	source,
    ingested_at

FROM read_parquet('data/raw/recommendations/run_date={{ run_date }}/*/{{ dataset_id }}.parquet');
