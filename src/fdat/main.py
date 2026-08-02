import logging

import uvicorn

from threading import Thread

from fdat.scheduler import FDATScheduler
from fdat.util.logging.levels import setup_logging_levels
from fdat.util.file.env import load_env


def main():
    setup_logging_levels() 
    load_env()

    scheduler = FDATScheduler()

    thread = Thread(target=scheduler.start, daemon=True)
    thread.start()

    uvicorn.run("fdat.api.main:app", host="127.0.0.1", port=8000)


if __name__ == "__main__":
    main()
