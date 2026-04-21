from analysis.services.base import AnalysisService
import pandas as pd


class RecommendationAnalysisService(AnalysisService):

    def get_recommendations(self, symbol: str) -> pd.DataFrame:
        sql = (self.sql_dir / "recommendations.sql").read_text()
        return self._query(sql, [symbol])
