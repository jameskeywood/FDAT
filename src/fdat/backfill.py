import logging

from datetime import UTC, datetime, timedelta
from sys import argv, exit

from fdat.app import FDATApplication

from fdat.util.logging.levels import setup_logging_levels
from fdat.util.file.env import load_env


def parse_date(value: str) -> datetime:
    return datetime.strptime(value, "%Y-%m-%d").replace(tzinfo=UTC)


def main() -> None:
    if len(argv) != 3:
        logging.error("Usage: uv run backfill <start_date> <end_date>")
        exit(1)

    setup_logging_levels() 
    load_env()

    logging.info("Starting backfill")

    start_date = parse_date(argv[1])
    end_date = parse_date(argv[2])

    if start_date >= end_date:
        logging.error("Error: start_date must be before end_date")
        exit(1)

    app = FDATApplication()

    current = start_date

    while current < end_date:
        next_day = current + timedelta(days=1)

        logging.info(f"Backfilling {current.date()}")

        app.ingest_price(current, next_day)
        app.ingest_recommendation(current, next_day)
        app.ingest_article(current, next_day)

        current = next_day

    app.transform(None, None)

    logging.info("Finished backfill")


if __name__ == "__main__":
    main()
