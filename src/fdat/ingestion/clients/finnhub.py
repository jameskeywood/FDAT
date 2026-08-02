import requests
import os

from datetime import datetime

from fdat.ingestion.models.article import Article
from fdat.util.time.timestamp import normalise_timestamp, filter_timestamp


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
            article = self._map_article(symbol, row)

            if filter_timestamp(article.timestamp, start_time, end_time):
                continue

            articles.append(article)

        return articles


    def _map_article(self, symbol, row):
        timestamp = normalise_timestamp(row["datetime"])

        return Article(symbol=symbol,
                       timestamp=timestamp,

                       title=str(row["headline"]),
                       summary=str(row.get("summary")),
                       content=str(row.get("content")),
                       source=str(row["source"]),

                       sentiment=None,

                       provider="finnhub")
