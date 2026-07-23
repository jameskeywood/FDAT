from ingestion.models.iceberg import IcebergModel

from datetime import datetime

class Recommendation(IcebergModel):
    symbol: str
    timestamp: datetime

    strongBuy: int
    buy: int
    hold: int
    sell: int
    strongSell: int

    source: str
