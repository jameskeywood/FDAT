import logging
from datetime import datetime

from fdat.ingestion.services.base import FetchService


logger = logging.getLogger(__name__)


class PriceFetchService(FetchService):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)


    def run(self,
            symbols: list[str],
            start_time: datetime,
            end_time: datetime,
            interval: str) -> None:

        logger.info(f"Starting price ingestion for {len(symbols)} symbols")
        
        for symbol in symbols:
            
            try:
                logger.info(f"Fetching {symbol} price")

                models = self.client.fetch_price(symbol, start_time, end_time, interval)

                if models is not None:
                    self.writer.write("market.prices", models)
                    logger.info(f"Saved price data for {symbol} ({len(models)} rows)")
                else:
                    logger.warning(f"No price data returned for {symbol}")

            except Exception:
                logger.exception(f"Failed to fetch {symbol} price")
