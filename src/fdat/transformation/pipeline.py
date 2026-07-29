from pyiceberg.catalog import load_catalog
from pathlib import Path
import duckdb
import logging


logger = logging.getLogger(__name__)


class TransformationPipeline:
    def __init__(self, db_path="data/analytics.duckdb"):
        self.conn = duckdb.connect(db_path) 


    def run(self):
        catalog = load_catalog(
            "local",
            **{
                "type": "sql",
                "uri": "sqlite:///./data/catalog.db",
                "warehouse": "./data/warehouse",
            }
        )

        self.conn.execute("INSTALL iceberg;")
        self.conn.execute("LOAD iceberg;")

        for table_name in ["prices", "recommendations"]:
            table = catalog.load_table(f"market.{table_name}")

            metadata_location = table.metadata_location

            self.conn.execute(f"""
                CREATE OR REPLACE TABLE {table_name} AS
                SELECT *
                FROM iceberg_scan('{metadata_location}');
            """)

        for table_name in ["articles"]:
            table = catalog.load_table(f"news.{table_name}")

            metadata_location = table.metadata_location

            self.conn.execute(f"""
                CREATE OR REPLACE TABLE {table_name} AS
                SELECT *
                FROM iceberg_scan('{metadata_location}');
            """)


        self.conn.close()
