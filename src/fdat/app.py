import logging
import uuid
from datetime import datetime, date, timedelta, timezone

from fdat.ingestion.services.price import PriceFetchService
from fdat.ingestion.services.recommendation import RecommendationFetchService
from fdat.ingestion.services.article import ArticleFetchService

from fdat.ingestion.storage.iceberg import IcebergWriter

from fdat.transformation.pipeline import TransformationPipeline

#from fdat.analysis.services.price import PriceAnalysisService
#from fdat.analysis.services.recommendation import RecommendationAnalysisService
#from fdat.analysis.graphs.plot import plot_price, plot_price_and_analyst_consensus

from fdat.config.instruments import SYMBOLS
from fdat.config.data import PROVIDERS


class FDATApplication:

    def __init__(self):
        self.symbols = SYMBOLS
        self.price_provider = PROVIDERS["price"]
        self.recommendation_provider = PROVIDERS["recommendation"]
        self.article_provider = PROVIDERS["article"]
        self.writer = IcebergWriter()


    def ingest_price(self, start_time, end_time, interval="1m"):

        logging.info("Starting price ingestion")

        price_ingestion = PriceFetchService(
            source=self.price_provider,
            writer=self.writer
        )

        price_ingestion.run(self.symbols, start_time, end_time, interval)

        logging.info("Finished price ingestion")


    def ingest_recommendation(self, start_time, end_time):

        logging.info("Starting recommendation ingestion")

        recommendation_ingestion = RecommendationFetchService(
            source=self.recommendation_provider,
            writer=self.writer
        )

        recommendation_ingestion.run(self.symbols, start_time, end_time)
     
        logging.info("Finished recommendation ingestion")


    def ingest_article(self, start_time: datetime, end_time: datetime):

        logging.info("Starting article ingestion")

        article_ingestion = ArticleFetchService(
            source=self.article_provider,
            writer=self.writer
        )

        article_ingestion.run(self.symbols, start_time, end_time)
     
        logging.info("Finished article ingestion")


    # start_time and end_time unused
    def transform(self, start_time: datetime, end_time: datetime):
        logging.info(f"Starting transformation")

        pipeline = TransformationPipeline()

        pipeline.run()

        logging.info(f"Finished transformation")


    '''
    # start_time and end_time unused
    def analyse(self, start_time: datetime, end_time: datetime):
        logging.info(f"Starting analysis")

        pa_service = PriceAnalysisService()
        ra_service = RecommendationAnalysisService()

        for symbol in self.symbols:
            price_df = pa_service.get_prices(symbol)
            recommendation_df = ra_service.get_recommendations(symbol)

            if not price_df.empty:
                plot_price(symbol, price_df, output=f"data/graphs/{symbol}_price.svg")
            if not price_df.empty and not recommendation_df.empty:
                plot_price_and_analyst_consensus(symbol, price_df, recommendation_df, output=f"data/graphs/{symbol}_price_and_rec.svg")
        
        logging.info(f"Finished analysis")
    '''

