SELECT
    symbol,
    date,
    open,
    high,
    low,
    close,
    volume
FROM prices
WHERE symbol = ?
ORDER BY date
