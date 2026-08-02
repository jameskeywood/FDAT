import os
import pandas as pd
import requests

from datetime import datetime, UTC

from fdat.ingestion.models.recommendation import Recommendation
from fdat.util.time.timestamp import normalise_timestamp, filter_timestamp


class FmpClient:

    def fetch_recommendation(
        self,
        symbol: str,
        start_time: datetime,
        end_time: datetime) -> list[Recommendation]:

        url = "https://financialmodelingprep.com/stable/grades-historical"

        params = {
            "symbol": symbol,
            "limit": 10,
            "apikey": os.getenv("FMP_API_KEY"),
        }

        # always returns the last 10 months of recommendations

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

            recommendation = self._map_recommendation(row)

            if filter_timestamp(recommendation.timestamp, start_time, end_time):
                continue

            recommendations.append(recommendation)

        return recommendations


    def _map_recommendation(self, row):
        timestamp = normalise_timestamp(row["date"])

        return Recommendation(symbol=str(row["symbol"]),
                              timestamp=timestamp,

                              strongBuy=int(row["analystRatingsStrongBuy"]),
                              buy=int(row["analystRatingsBuy"]),
                              hold=int(row["analystRatingsHold"]),
                              sell=int(row["analystRatingsSell"]),
                              strongSell=int(row["analystRatingsStrongSell"]),

                              consensus=None,

                              provider="fmp")
