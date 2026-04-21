import logging
from datetime import datetime
from ingestion.services.base import FetchService
from ingestion.storage.parquet_store import ParquetStore


logger = logging.getLogger(__name__)


class RecommendationFetchService(FetchService):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.store = ParquetStore("data/raw/recommendations")


    def run(self, symbols, limit):
        logger.info(f"Starting recommendation ingestion for {len(symbols)} symbols")

        for symbol in symbols:

            try:
                logger.info(f"Fetching {symbol} recommendation")

                df = self.client.fetch_recommendation(symbol, limit)

                df.reset_index(inplace=True)
                df["run_date"] = self.run_date
                df["dataset_id"] = self.dataset_id
                df["ingested_at"] = datetime.utcnow()

                if df is not None:
                    self.store.save(self.run_date, self.dataset_id, df)
                    logger.info(f"Saved recommendation data for {symbol} ({len(df)} rows)")
                else:
                    logger.warning(f"No recommendation data returned for {symbol}")

            except Exception:
                logger.exception(f"Failed to fetch {symbol} recommendation")
