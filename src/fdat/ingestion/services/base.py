import logging

from fdat.ingestion.clients.yahoo import YahooFinanceClient
from fdat.ingestion.clients.fmp import FmpClient
from fdat.ingestion.clients.newsapi import NewsApiClient


logger = logging.getLogger(__name__)


CLIENTS = {
    "yahoo": YahooFinanceClient(),
    "fmp": FmpClient(),
    "newsapi": NewsApiClient()
}


class FetchService:
    def __init__(self, *, source, writer):
        self.client = CLIENTS[source]
        self.writer = writer
