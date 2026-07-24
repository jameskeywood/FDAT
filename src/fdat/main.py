import logging
import uuid
from datetime import datetime, date

from fdat.ingestion.services.price import PriceFetchService
from fdat.ingestion.services.recommendation import RecommendationFetchService

from fdat.ingestion.storage.iceberg import IcebergWriter

from fdat.transformation.pipeline import TransformationPipeline

from fdat.analysis.services.price import PriceAnalysisService
from fdat.analysis.services.recommendation import RecommendationAnalysisService
from fdat.analysis.graphs.plot import plot_price, plot_price_and_analyst_consensus

from fdat.config.instruments import SYMBOLS
from fdat.config.data import SOURCES

from fdat.util.env import load_env


class FDATApplication:

    def __init__(self):
        self.run_date = str(date.today())
        self.dataset_id = uuid.uuid4().hex[:12]
        self.symbols = SYMBOLS
        self.price_source = SOURCES["price"]
        self.recommendation_source = SOURCES["recommendation"]
        self.writer = IcebergWriter()


    def ingest_price(self,start: str | None = None, end: str | None = None):

        logging.info(f"Starting price ingestion for batch {self.dataset_id}, date {self.run_date}")

        price_ingestion = PriceFetchService(
            run_date=self.run_date,
            dataset_id=self.dataset_id,
            source=self.price_source,
            writer=self.writer
        )

        price_ingestion.run(self.symbols, start, end)

        logging.info(f"Finished price ingestion for batch {self.dataset_id}, date {self.run_date}")


    def ingest_recommendation(self, limit: int):

        logging.info(f"Starting recommendation ingestion for batch {self.dataset_id}, date {self.run_date}")

        recommendation_ingestion = RecommendationFetchService(
            run_date=self.run_date,
            dataset_id=self.dataset_id,
            source=self.recommendation_source,
            writer=self.writer
        )

        recommendation_ingestion.run(self.symbols, limit)
     
        logging.info(f"Finished recommendation ingestion for batch {self.dataset_id}, date {self.run_date}")


    def transform(self):
        logging.info(f"Starting transformation for batch {self.dataset_id}, date {self.run_date}")

        pipeline = TransformationPipeline()

        pipeline.run()

        logging.info(f"Finished transformation for batch {self.dataset_id}, date {self.run_date}")


    def analyse(self):
        logging.info(f"Starting analysis")

        pa_service = PriceAnalysisService()
        ra_service = RecommendationAnalysisService()

        for symbol in self.symbols:
            price_df = pa_service.get_prices(symbol)
            recommendation_df = ra_service.get_recommendations(symbol)

            if not price_df.empty:
                plot_price(symbol, price_df, output=f"data/graphs/{symbol}_price.png")
            if not price_df.empty and not recommendation_df.empty:
                plot_price_and_analyst_consensus(symbol, price_df, recommendation_df, output=f"data/graphs/{symbol}_price_and_rec.png")
        
        logging.info(f"Finished analysis")


    def run_backfill(self):
        self.ingest_price("2026-01-01", self.run_date)
        self.ingest_recommendation(10)

        self.transform()

        self.analyse()


    def run_batch(self):
        self.ingest_price()
        self.ingest_recommendation(1)

        self.transform()

        self.analyse()


    def run(self):
        logging.basicConfig(
            level=logging.INFO,
            format="%(asctime)s | %(levelname)s | %(name)s | %(message)s"
        )

        load_env()

        self.run_backfill()
        #self.run_batch()

def main():
    app = FDATApplication()
    app.run()
