import os
import pandas as pd
import requests

from datetime import datetime, UTC

from fdat.ingestion.models.recommendation import Recommendation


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
            timestamp = datetime.fromisoformat(row["date"]).replace(tzinfo=UTC)

            if self._filter_date(timestamp, start_time, end_time):
                continue

            recommendations.append(
                    self._map_recommendation(timestamp, row)
            )

        return recommendations

    
    def _filter_date(self, timestamp, start_time, end_time):
        if timestamp < start_time:
            return True
        
        if timestamp > end_time:
            return True

        return False


    def _map_recommendation(self, timestamp, row):
        return Recommendation(symbol=str(row["symbol"]),
                              timestamp=timestamp,

                              strongBuy=int(row["analystRatingsStrongBuy"]),
                              buy=int(row["analystRatingsBuy"]),
                              hold=int(row["analystRatingsHold"]),
                              sell=int(row["analystRatingsSell"]),
                              strongSell=int(row["analystRatingsStrongSell"]),

                              provider="fmp")
