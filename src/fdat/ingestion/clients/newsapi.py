import requests
import os

from datetime import datetime

from fdat.ingestion.models.article import Article


class NewsApiClient:

    BASE_URL = "https://newsapi.org/v2"

    def fetch_article(
        self,
        symbol: str,
        start_time: datetime,
        end_time: datetime
    ) -> list[Article]:

        response = requests.get(
            f"{self.BASE_URL}/everything",
            params={
                "q": symbol,
                "language": "en",
                "from": start_time.isoformat(),
                "to": end_time.isoformat(),
                "pageSize": 100,
                "sortBy": "publishedAt",
                "apiKey": os.getenv("NEWS_API_KEY"),
            },
            timeout=30,
        )

        response.raise_for_status()

        data = response.json()

        articles = []

        for row in data["articles"]:
            articles.append(self._map_article(symbol, row))

        return articles

    def _map_article(self, symbol, row):
        return Article(symbol=symbol,
                       timestamp=row["publishedAt"],
                       title=row["title"],
                       summary=row.get("description"),
                       content=row.get("content"),
                       source=row["source"]["name"],
                       provider="newsapi")

