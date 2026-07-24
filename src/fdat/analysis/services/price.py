import pandas as pd

from fdat.analysis.services.base import AnalysisService


class PriceAnalysisService(AnalysisService):

    def get_prices(self, symbol: str) -> pd.DataFrame:
        sql = (self.sql_dir / "prices.sql").read_text()
        return self._query(sql, [symbol])

