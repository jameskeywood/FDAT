SELECT
    symbol,
	timestamp,
    strongBuy,
    buy,
    hold,
    sell,
    strongSell,
FROM recommendations
WHERE symbol = ?
ORDER BY timestamp
