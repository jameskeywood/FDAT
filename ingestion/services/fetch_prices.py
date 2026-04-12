import logging
from datetime import datetime
from ingestion.clients.yahoo_client import YahooFinanceClient
from ingestion.storage.parquet_store import ParquetStore


logger = logging.getLogger(__name__)


class FetchPriceService:
    def __init__(self, *, run_date, dataset_id: str):
        self.run_date = run_date
        self.dataset_id = dataset_id
        self.client = YahooFinanceClient()
        self.store = ParquetStore("data/raw/prices")


    def run(self,
            symbols, 
            start: str | None = None, 
            end: str | None=None):

        logger.info(f"Starting price ingestion for {len(symbols)} symbols")
        
        for symbol in symbols:

            if start is None or end is None:
                last_day = self.client.get_last_available_trading_day(symbol)
                start = last_day
                end = last_day

            try:
                logger.info(f"Fetching {symbol} price")

                df = self.client.fetch_price(symbol, start)

                df.reset_index(inplace=True)
                df["run_date"] = self.run_date
                df["dataset_id"] = self.dataset_id
                df["ingested_at"] = datetime.utcnow()
                df["symbol"] = symbol

                if df is not None:
                    self.store.save(self.run_date, self.dataset_id, df)
                    logger.info(f"Saved price data for {symbol} ({len(df)} rows)")
                else:
                    logger.warning(f"No price data returned for {symbol}")

            except Exception:
                logger.exception(f"Failed to fetch {symbol} price")
