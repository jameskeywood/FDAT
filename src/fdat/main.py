import logging

from fdat.scheduler import FDATScheduler
from fdat.util.file.env import load_env


def main():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    )

    logging.getLogger("httpx").setLevel(logging.WARNING)
    logging.getLogger("huggingface_hub").setLevel(logging.WARNING)
    logging.getLogger("transformers").setLevel(logging.WARNING)
    
    load_env()

    scheduler = FDATScheduler()
    scheduler.start()
