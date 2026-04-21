import os
import pandas as pd
import requests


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

        df["source"] = "fmp"

        return df
