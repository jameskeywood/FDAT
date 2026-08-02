from fastapi import APIRouter

from fdat.api.database import query


prices_router = APIRouter()


@prices_router.get("/ohlcv/{symbol}")
def get_ohlcv(symbol: str):
    sql = """
        SELECT
            timestamp,
            open,
            high,
            low,
            close,
            volume
        FROM prices
        WHERE symbol = ?
        ORDER BY timestamp;
    """

    ohlcv = query(sql, (symbol,))

    return {
        "symbol": symbol,
        "ohlcv": ohlcv
    }

