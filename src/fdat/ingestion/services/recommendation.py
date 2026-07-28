import logging
from datetime import datetime

from fdat.ingestion.services.base import FetchService


logger = logging.getLogger(__name__)


class RecommendationFetchService(FetchService):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)


    def run(self, symbols, limit):
        logger.info(f"Starting recommendation ingestion for {len(symbols)} symbols")

        for symbol in symbols:

            try:
                logger.info(f"Fetching {symbol} recommendation")

                models = self.client.fetch_recommendation(symbol, limit)

                if models is not None:
                    self.writer.write("market.recommendations", models)
                    logger.info(f"Saved recommendation data for {symbol} ({len(models)} rows)")
                else:
                    logger.warning(f"No recommendation data returned for {symbol}")

            except Exception:
                logger.exception(f"Failed to fetch {symbol} recommendation")
