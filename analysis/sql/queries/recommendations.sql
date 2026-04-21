SELECT
    symbol,
	date,
    strong_buy,
    buy,
    hold,
    sell,
    strong_sell,
FROM recommendations
WHERE symbol = ?
ORDER BY date
