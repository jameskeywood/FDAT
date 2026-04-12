import logging
import uuid
from datetime import datetime, date

from ingestion.services.fetch_prices import FetchPriceService
from ingestion.services.fetch_recommendations import FetchRecommendationService

from transformation.pipeline import TransformationPipeline

from analysis.services.price_analysis import PriceAnalysis
from analysis.charts.plot import plot_price

from config.instruments import SYMBOLS


def get_run_context():
    """Return consistent run metadata."""
    return {
        "dataset_id": uuid.uuid4().hex[:12],
        "run_date": date.today(),
    }


def ingest(run_date: str, 
           dataset_id: str,
           start: str | None = None,
           end: str | None = None):

    logging.info(f"Starting ingestion for batch {dataset_id}, date {run_date}")

    price_ingestion = FetchPriceService(
        run_date=run_date,
        dataset_id=dataset_id,
    )

    recommendation_ingestion = FetchRecommendationService(
        run_date=run_date,
        dataset_id=dataset_id,
    )

    price_ingestion.run(SYMBOLS, start, end)
    recommendation_ingestion.run(SYMBOLS)
 
    logging.info(f"Finished ingestion for batch {dataset_id}, date {run_date}")


def transform(run_date, dataset_id):
    logging.info(f"Starting transformation for batch {dataset_id}, date {run_date}")

    pipeline = TransformationPipeline()

    pipeline.run(run_date=run_date,
                 dataset_id=dataset_id)

    logging.info(f"Finished transformation for batch {dataset_id}, date {run_date}")


def analyse():
    logging.info(f"Starting analysis")

    pa = PriceAnalysis()

    for symbol in SYMBOLS:
        df = pa.get_prices(symbol)
        plot_price(symbol, df, output=f"images/{symbol}.png")
    
    logging.info(f"Finished analysis")


def run_backfill():
    context = get_run_context()
    
    run_date = context["run_date"]
    dataset_id = context["dataset_id"]

    ingest(run_date, dataset_id, "2020-01-01", run_date)
    transform(run_date, dataset_id)
    analyse()


def run_batch():
    context = get_run_context()
    
    run_date = context["run_date"]
    dataset_id = context["dataset_id"]

    ingest(run_date, dataset_id)
    transform(run_date, dataset_id)
    analyse()


if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    )

    run_backfill()
    run_batch()
