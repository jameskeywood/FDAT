from fastapi import APIRouter

from fdat.api.database import query


symbols_router = APIRouter()


@symbols_router.get("/")
def get_symbols():
    sql = """
        SELECT distinct symbol
        FROM prices;
    """

    symbols = query(sql)

    return {
        "symbols": symbols
    }
