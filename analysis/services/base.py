import duckdb
import pandas as pd
from pathlib import Path


class AnalysisService:
    def __init__(self):
        self.db_path = "data/warehouse.duckdb"
        self.sql_dir = Path(__file__).resolve().parents[1] / "sql" / "queries"

    def _query(self, sql: str, params=None) -> pd.DataFrame:
        con = duckdb.connect(self.db_path)
        try:
            return con.execute(sql, params or []).df()
        finally:
            con.close()

