from fastapi import APIRouter

from fdat.api.database import query


articles_router = APIRouter()


@articles_router.get("/sentiment/{symbol}")
def get_sentiment(symbol: str):
    sql = """
        SELECT
            timestamp,
            sentiment
        FROM articles
        WHERE symbol = ?
        ORDER BY timestamp;
    """

    sentiment = query(sql, (symbol,))

    return {
        "symbol": symbol,
        "sentiment": sentiment
    }
