from pathlib import Path
from jinja2 import Template
import duckdb
import logging


logger = logging.getLogger(__name__)


class TransformationPipeline:
    def __init__(self, db_path="data/warehouse.duckdb"):
        self.conn = duckdb.connect(db_path)
        self.sql_path = Path("transformation/sql")

    def _run_sql_file(self, *, run_date, dataset_id: str, path: Path):
        logger.info(f"Running {path}")

        with open(path) as f:
            template = Template(f.read())
            sql = template.render(
                run_date=run_date,
                dataset_id=dataset_id
            )
            self.conn.execute(sql)

    def run(self, *, run_date, dataset_id: str, price_source: str, recommendation_source: str):
        for file in sorted((self.sql_path / "schema").glob("*.sql")):

            self._run_sql_file(run_date=run_date,
                               dataset_id=dataset_id,
                               path=file)


        self._run_sql_file(
            run_date=run_date,
            dataset_id=dataset_id,
            path=self.sql_path / "models" / (price_source + "_prices.sql"))

        self._run_sql_file(
            run_date=run_date,
            dataset_id=dataset_id,
            path=self.sql_path / "models" / (recommendation_source + "_recommendations.sql"))

        logger.info("Transformation complete")

