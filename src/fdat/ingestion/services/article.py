import logging
from datetime import datetime

from fdat.ingestion.services.base import FetchService

from fdat.ml.sentiment.finbert import FinbertClassifier


logger = logging.getLogger(__name__)


class ArticleFetchService(FetchService):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)


    def run(self,
            symbols: list[str],
            start_time: datetime,
            end_time: datetime) -> None:

        logger.info(f"Starting article ingestion for {len(symbols)} symbols")

        for symbol in symbols:

            try:
                logger.info(f"Fetching {symbol} articles")

                models = self.client.fetch_article(symbol, start_time, end_time)

                # process sentiment score
                classifier = FinbertClassifier()
                for model in models:
                    sentiment = classifier.calculate_sentiment(model.title, model.summary)
                    model.sentiment = sentiment

                if models is not None:
                    self.writer.write("news.articles", models)
                    logger.info(f"Saved article data for {symbol} ({len(models)} rows)")
                else:
                    logger.warning(f"No article data returned for {symbol}")

            except Exception:
                logger.exception(f"Failed to fetch {symbol} articles")
