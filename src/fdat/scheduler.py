from typing import Callable

from time import sleep

from dataclasses import dataclass

from pathlib import Path
from datetime import time, timedelta, datetime, UTC

from fdat.app import FDATApplication
from fdat.util.file.json import ensure_file, get_last_updated, set_last_updated


@dataclass(frozen=True)
class Job:
    name: str
    run_time: time
    function: Callable[[], None]


class FDATScheduler:
    def __init__(self) -> None:
        self.app = FDATApplication()
        self.metadata_filepath = Path("data/metadata.json")

        ensure_file(self.metadata_filepath)

        self._load_jobs()

    def _load_jobs(self) -> list[Job]:
        self.jobs = [
            Job(
                name="price",
                run_time=time(hour=12, minute=00),
                function=self.app.ingest_price
            ),
            Job(
                name="recommendation",
                run_time=time(hour=12, minute=00),
                function=self.app.ingest_recommendation
            ),
            Job(
                name="article",
                run_time=time(hour=12, minute=00),
                function=self.app.ingest_article
            ),
            Job(
                name="transform",
                run_time=time(hour=12, minute=00),
                function=self.app.transform
            ),
            Job(
                name="analyse",
                run_time=time(hour=12, minute=00),
                function=self.app.analyse
            )
        ]

    
    # we want all the data from T-2
    def _get_start_end_times(self, scheduled: datetime) -> tuple[datetime, datetime]:
        target_date = (scheduled - timedelta(days=2)).date()

        start_time = datetime.combine(
            target_date,
            datetime.min.time(),
            tzinfo=UTC,
        )

        end_time = start_time + timedelta(days=1)

        return start_time, end_time

    
    def _run_job(self, job: Job):
        now = datetime.now(UTC)
        scheduled = datetime.combine(now.date(), job.run_time, tzinfo=UTC)
        last_run = get_last_updated(self.metadata_filepath, job.name)

        # too early
        if now < scheduled:
            return

        # already ran today
        if last_run is not None and last_run >= scheduled:
            return

        start_time, end_time = self._get_start_end_times(scheduled)

        job.function(start_time, end_time)
        set_last_updated(self.metadata_filepath, job.name, now)


    def start(self):
        while True:
            for job in self.jobs:
                self._run_job(job)

            sleep(60)

