INSERT INTO recommendations
SELECT
	run_date,
	dataset_id,

    symbol,
	date,
    analystRatingsStrongBuy as strong_buy,
    analystRatingsBuy as buy,
    analystRatingsHold as hold,
    analystRatingsSell as sell,
    analystRatingsStrongSell as strong_sell,

	source,
    ingested_at

FROM read_parquet('data/raw/recommendations/run_date={{ run_date }}/*/{{ dataset_id }}.parquet');

