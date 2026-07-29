import os
import pandas as pd
import requests

from datetime import datetime, UTC

from fdat.ingestion.models.recommendation import Recommendation


class FmpClient:

    def fetch_recommendation(
        self,
        symbol: str,
        limit: int = 1000,
        interval: str = "1mo"):

        url = "https://financialmodelingprep.com/stable/grades-historical"

        params = {
            "symbol": symbol,
            "limit": limit,
            "apikey": os.getenv("FMP_API_KEY"),
        }

        response = requests.get(url, params=params, timeout=10)

        if response.status_code != 200:
            raise RuntimeError(
                f"FMP request failed: {response.status_code} - {response.text}"
            )

        data = response.json()
        df = pd.DataFrame(data)

        if df.empty:
            return None

        recommendations = []

        for row in df.to_dict("records"):
            recommendations.append(
                    self._map_recommendation(row)
            )

        return recommendations


    def _map_recommendation(self, row):
        timestamp = datetime.fromisoformat(row["date"]).replace(tzinfo=UTC)

        return Recommendation(symbol=str(row["symbol"]),
                              timestamp=timestamp,

                              strongBuy=int(row["analystRatingsStrongBuy"]),
                              buy=int(row["analystRatingsBuy"]),
                              hold=int(row["analystRatingsHold"]),
                              sell=int(row["analystRatingsSell"]),
                              strongSell=int(row["analystRatingsStrongSell"]),

                              provider="fmp")
