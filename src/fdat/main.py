import logging
import uuid
from datetime import datetime, date

from fdat.ingestion.services.price import PriceFetchService
from fdat.ingestion.services.recommendation import RecommendationFetchService
from fdat.ingestion.services.article import ArticleFetchService

from fdat.ingestion.storage.iceberg import IcebergWriter

from fdat.transformation.pipeline import TransformationPipeline

from fdat.analysis.services.price import PriceAnalysisService
from fdat.analysis.services.recommendation import RecommendationAnalysisService
from fdat.analysis.graphs.plot import plot_price, plot_price_and_analyst_consensus

from fdat.config.instruments import SYMBOLS
from fdat.config.data import PROVIDERS

from fdat.util.env import load_env


class FDATApplication:

    def __init__(self):
        self.symbols = SYMBOLS
        self.price_provider = PROVIDERS["price"]
        self.recommendation_provider = PROVIDERS["recommendation"]
        self.article_provider = PROVIDERS["article"]
        self.writer = IcebergWriter()


    def ingest_price(self,start: str | None = None, end: str | None = None):

        logging.info("Starting price ingestion")

        price_ingestion = PriceFetchService(
            source=self.price_provider,
            writer=self.writer
        )

        price_ingestion.run(self.symbols, start, end)

        logging.info("Finished price ingestion")


    def ingest_recommendation(self, limit: int):

        logging.info("Starting recommendation ingestion")

        recommendation_ingestion = RecommendationFetchService(
            source=self.recommendation_provider,
            writer=self.writer
        )

        recommendation_ingestion.run(self.symbols, limit)
     
        logging.info("Finished recommendation ingestion")


    def ingest_article(self, limit: int):

        logging.info("Starting article ingestion")

        article_ingestion = ArticleFetchService(
            source=self.article_provider,
            writer=self.writer
        )

        article_ingestion.run(self.symbols, limit)
     
        logging.info("Finished article ingestion")


    def transform(self):
        logging.info(f"Starting transformation")

        pipeline = TransformationPipeline()

        pipeline.run()

        logging.info(f"Finished transformation")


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
        self.ingest_price("2026-01-01", str(date.today()))
        self.ingest_recommendation(10)
        self.ingest_article(100)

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
