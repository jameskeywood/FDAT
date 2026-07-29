from datetime import datetime

from fdat.ingestion.models.iceberg import IcebergModel


class Article(IcebergModel):
    symbol: str
    timestamp: datetime

    title: str
    content: str
    source: str

    provider: str
