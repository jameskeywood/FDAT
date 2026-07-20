from ingestion.models.iceberg import IcebergModel

from datetime import datetime

class Price(IcebergModel):
    symbol: str
    timestamp: datetime

    open: float
    high: float
    low: float
    close: float
    volume: int

    source: str
