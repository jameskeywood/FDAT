from fastapi import APIRouter

from fdat.api.database import query


recommendations_router = APIRouter()


@recommendations_router.get("/consensus/{symbol}")
def get_consensus(symbol: str):
    sql = """
        SELECT
            timestamp,
            consensus
        FROM recommendations
        WHERE symbol = ?
        ORDER BY timestamp;
    """

    consensus = query(sql, (symbol,))

    return {
        "symbol": symbol,
        "consensus": consensus
    }
