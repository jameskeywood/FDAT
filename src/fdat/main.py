import logging

import uvicorn

from threading import Thread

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

    thread = Thread(target=scheduler.start, daemon=True)
    thread.start()

    uvicorn.run("fdat.api.main:app", host="127.0.0.1", port=8000)
