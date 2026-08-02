from datetime import datetime

from fdat.ingestion.models.iceberg import IcebergModel


class Article(IcebergModel):
    symbol: str
    timestamp: datetime

    title: str
    summary: str | None
    content: str | None
    source: str

    sentiment: float | None

    provider: str
