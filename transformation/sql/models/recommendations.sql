INSERT INTO recommendations
SELECT
	run_date,
	dataset_id,

    symbol,
    period,
    strongBuy AS strong_buy,
    buy,
    hold,
    sell,
    strongSell AS strong_sell,

	source,
    ingested_at

FROM read_parquet('data/raw/recommendations/run_date={{ run_date }}/*/{{ dataset_id }}.parquet');

