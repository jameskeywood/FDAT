import logging

from fdat.ingestion.clients.yahoo import YahooFinanceClient
from fdat.ingestion.clients.fmp import FmpClient


logger = logging.getLogger(__name__)


CLIENTS = {
    "yahoo": YahooFinanceClient(),
    "fmp": FmpClient()
}


class FetchService:
    def __init__(self, *, run_date, dataset_id: str, source, writer):
        self.run_date = run_date
        self.dataset_id = dataset_id
        self.client = CLIENTS[source]
        self.writer = writer
