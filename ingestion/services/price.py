import logging
from datetime import datetime
from ingestion.services.base import FetchService
#from ingestion.storage.parquet_store import ParquetStore


logger = logging.getLogger(__name__)


class PriceFetchService(FetchService):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)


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

                models = self.client.fetch_price(symbol, start, end)

                #df.reset_index(inplace=True)
                #df["run_date"] = self.run_date
                #df["dataset_id"] = self.dataset_id
                #df["ingested_at"] = datetime.utcnow()

                if models is not None:
                    #self.store.save(self.run_date, self.dataset_id, df)

                    self.writer.write(self.run_date,
                                      self.dataset_id,
                                      "market.prices",
                                      models)
                    logger.info(f"Saved price data for {symbol} ({len(models)} rows)")
                else:
                    logger.warning(f"No price data returned for {symbol}")

            except Exception:
                logger.exception(f"Failed to fetch {symbol} price")
