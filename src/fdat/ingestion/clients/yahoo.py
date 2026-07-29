import yfinance as yf
from datetime import datetime

from fdat.ingestion.models.price import Price
from fdat.ingestion.models.recommendation import Recommendation


class YahooFinanceClient:
    
    def fetch_price(
        self,
        symbol: str,
        start_time: datetime,
        end_time: datetime,
        interval: str = "1d") -> list[Price] | None:

        ticker = yf.Ticker(symbol)

        df = ticker.history(start=start_time.date().isoformat(),
                            end=end_time.date().isoformat(),
                            interval=interval)

        if df.empty:
            return None

        df = df.reset_index()
        prices = []

        for row in df.to_dict("records"):
            prices.append(
                self._map_price(symbol, row)        
            )

        return prices

    def _map_price(self, symbol, row):
        return Price(symbol=symbol,
                     timestamp=row["Date"],

                     open=float(row["Open"]),
                     high=float(row["High"]),
                     low=float(row["Low"]),
                     close=float(row["Close"]),
                     volume=int(row["Volume"]),

                     provider="yahoo")

