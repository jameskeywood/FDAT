SELECT
    symbol,
    timestamp,
    open,
    high,
    low,
    close,
    volume
FROM prices
WHERE symbol = ?
ORDER BY timestamp
