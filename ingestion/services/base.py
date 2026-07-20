import logging
from ingestion.clients.yahoo import YahooFinanceClient
from ingestion.clients.fmp import FmpClient
from ingestion.storage.iceberg import IcebergWriter


logger = logging.getLogger(__name__)


CLIENTS = {
    "yahoo": YahooFinanceClient(),
    "fmp": FmpClient()
}


class FetchService:
    def __init__(self, *, run_date, dataset_id: str, source):
        self.run_date = run_date
        self.dataset_id = dataset_id
        self.client = CLIENTS[source]
        self.writer = IcebergWriter()
