import logging

from fdat.scheduler import FDATScheduler
from fdat.util.file.env import load_env


def main():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    )
    
    load_env()

    scheduler = FDATScheduler()
    scheduler.start()
