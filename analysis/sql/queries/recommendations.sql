SELECT
    symbol,
	date,
    strongBuy,
    buy,
    hold,
    sell,
    strongSell,
FROM recommendations
WHERE symbol = ?
ORDER BY date
