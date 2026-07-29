from fdat.ingestion.clients.yahoo import YahooFinanceClient
from fdat.ingestion.clients.fmp import FmpClient
from fdat.ingestion.clients.newsapi import NewsApiClient
from fdat.ingestion.clients.finnhub import FinnhubClient


CLIENTS = {
    "yahoo": YahooFinanceClient(),
    "fmp": FmpClient(),
    "newsapi": NewsApiClient(),
    "finnhub": FinnhubClient()
}


class FetchService:
    def __init__(self, *, source, writer):
        self.client = CLIENTS[source]
        self.writer = writer
