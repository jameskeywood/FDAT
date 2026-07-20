from ingestion.models.iceberg import IcebergModel

from datetime import date

class Recommendation(IcebergModel):
    symbol: str
    date: date

    strongBuy: int
    buy: int
    hold: int
    sell: int
    strongSell: int

    source: str
