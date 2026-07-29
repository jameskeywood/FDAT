import requests
import os

from fdat.ingestion.models.article import Article


class FinnhubClient:

    BASE_URL = "https://finnhub.io/api/v1"

    def fetch_article(
        self,
        symbol: str,
        from_date: str,
        to_date: str,
    ) -> list[Article]:

        response = requests.get(
            f"{self.BASE_URL}/company-news",
            params={
                "symbol": symbol,
                "from": from_date,
                "to": to_date,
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
