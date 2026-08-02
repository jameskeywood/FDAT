from datetime import datetime

from fdat.ingestion.models.iceberg import IcebergModel

class Recommendation(IcebergModel):
    symbol: str
    timestamp: datetime

    strongBuy: int
    buy: int
    hold: int
    sell: int
    strongSell: int

    consensus: float | None

    provider: str
