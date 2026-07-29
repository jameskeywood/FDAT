import requests
import os

from datetime import datetime

from fdat.ingestion.models.article import Article


class FinnhubClient:

    BASE_URL = "https://finnhub.io/api/v1"

    def fetch_article(
        self,
        symbol: str,
        start_time: datetime,
        end_time: datetime,
    ) -> list[Article]:

        response = requests.get(
            f"{self.BASE_URL}/company-news",
            params={
                "symbol": symbol,
                "from": start_time.date().isoformat(), # finnhub API only accepts
                "to": end_time.date().isoformat(),     # date inputs, not timestamps
                "token": os.getenv("FINNHUB_API_KEY"),
            },
            timeout=30,
        )

        response.raise_for_status()

        data = response.json()

        articles = []

        for row in data:
            articles.append(self._map_article(symbol, row))

        return articles


    def _map_article(self, symbol, row):
        return Article(symbol=symbol,
                       timestamp=row["datetime"],
                       title=row["headline"],
                       summary=row.get("summary"),
                       content=row.get("content"),
                       source=row["source"],
                       provider="finnhub")
