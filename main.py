import logging
import uuid
from datetime import datetime, date

from ingestion.services.price import PriceFetchService
from ingestion.services.recommendation import RecommendationFetchService

from transformation.pipeline import TransformationPipeline

from analysis.services.price import PriceAnalysisService
from analysis.services.recommendation import RecommendationAnalysisService
from analysis.graphs.plot import plot_price, plot_price_and_analyst_consensus

from config.instruments import SYMBOLS
from config.data import SOURCES

from util.env import load_env


def get_run_context():
    """Return consistent run metadata."""
    return {
        "run_date": date.today(),
        "dataset_id": uuid.uuid4().hex[:12],
        "symbols": SYMBOLS,
        "price_source": SOURCES["price"],
        "recommendation_source": SOURCES["recommendation"]
    }


def ingest_price(run_date: str,
                 dataset_id: str,
                 symbols: list[str],
                 price_source: str,
                 start: str | None = None,
                 end: str | None = None):

    logging.info(f"Starting price ingestion for batch {dataset_id}, date {run_date}")

    price_ingestion = PriceFetchService(
        run_date=run_date,
        dataset_id=dataset_id,
        source=price_source
    )

    price_ingestion.run(SYMBOLS, start, end)

    logging.info(f"Finished price ingestion for batch {dataset_id}, date {run_date}")


def ingest_recommendation(run_date: str, 
                          dataset_id: str,
                          symbols: list[str],
                          recommendation_source: str,
                          limit: int):

    logging.info(f"Starting recommendation ingestion for batch {dataset_id}, date {run_date}")

    recommendation_ingestion = RecommendationFetchService(
        run_date=run_date,
        dataset_id=dataset_id,
        source=recommendation_source
    )

    recommendation_ingestion.run(SYMBOLS, limit)
 
    logging.info(f"Finished recommendation ingestion for batch {dataset_id}, date {run_date}")


def transform(run_date, dataset_id, price_source, recommendation_source):
    logging.info(f"Starting transformation for batch {dataset_id}, date {run_date}")

    pipeline = TransformationPipeline()

    pipeline.run(run_date=run_date,
                 dataset_id=dataset_id,
                 price_source=price_source,
                 recommendation_source=recommendation_source)

    logging.info(f"Finished transformation for batch {dataset_id}, date {run_date}")


def analyse(symbols):
    logging.info(f"Starting analysis")

    pa_service = PriceAnalysisService()
    ra_service = RecommendationAnalysisService()

    for symbol in symbols:
        price_df = pa_service.get_prices(symbol)
        recommendation_df = ra_service.get_recommendations(symbol)

        if not price_df.empty:
            plot_price(symbol, price_df, output=f"data/graphs/{symbol}_price.png")
        if not price_df.empty and not recommendation_df.empty:
            plot_price_and_analyst_consensus(symbol, price_df, recommendation_df, output=f"data/graphs/{symbol}_price_and_rec.png")
    
    logging.info(f"Finished analysis")


def run_backfill():
    context = get_run_context()
    
    run_date = context["run_date"]
    dataset_id = context["dataset_id"]
    symbols = context["symbols"]
    price_source = context["price_source"]
    recommendation_source = context["recommendation_source"]

    ingest_price(run_date, dataset_id, symbols, price_source, "2020-01-01", run_date)
    ingest_recommendation(run_date, dataset_id, symbols, recommendation_source, 10)

    transform(run_date, dataset_id, price_source, recommendation_source)

    analyse(symbols)


def run_batch():
    context = get_run_context()
    
    run_date = context["run_date"]
    dataset_id = context["dataset_id"]
    symbols = context["symbols"]
    price_source = context["price_source"]
    recommendation_source = context["recommendation_source"]

    ingest_price(run_date, dataset_id, symbols, price_source)
    ingest_recommendation(run_date, dataset_id, symbols, recommendation_source, 1)

    transform(run_date, dataset_id, price_source, recommendation_source)

    analyse(symbols)


if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    )

    load_env()

    run_backfill()
    #run_batch()
