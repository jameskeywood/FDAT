import requests
import os

from datetime import datetime

from fdat.ingestion.models.article import Article
from fdat.util.time.timestamp import normalise_timestamp, filter_timestamp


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
                "from": start_time.isoformat(), # this accepts actual
                "to": end_time.isoformat(),     # timestamp parameters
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
            article = self._map_article(symbol, row)

            if filter_timestamp(article.timestamp, start_time, end_time):
                continue

            articles.append(article)

        return articles

    def _map_article(self, symbol, row):
        timestamp = normalise_timestamp(row["publishedAt"])

        return Article(symbol=symbol,
                       timestamp=timestamp,

                       title=row["title"],
                       summary=row.get("description"),
                       content=row.get("content"),
                       source=row["source"]["name"],

                       sentiment=None,

                       provider="newsapi")

