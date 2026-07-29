from datetime import datetime

from fdat.ingestion.models.iceberg import IcebergModel

class Price(IcebergModel):
    symbol: str
    timestamp: datetime

    open: float
    high: float
    low: float
    close: float
    volume: int

    provider: str
