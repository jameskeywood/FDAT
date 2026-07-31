import yfinance as yf
from datetime import datetime

from fdat.ingestion.models.price import Price
from fdat.ingestion.models.recommendation import Recommendation

from fdat.util.time.timestamp import normalise_timestamp, filter_timestamp


class YahooFinanceClient:
    
    def fetch_price(
        self,
        symbol: str,
        start_time: datetime,
        end_time: datetime,
        interval: str = "1d") -> list[Price] | None:

        ticker = yf.Ticker(symbol)

        df = ticker.history(start=start_time.date().isoformat(), # only accepts
                            end=end_time.date().isoformat(),     # date inputs
                            interval=interval)

        if df.empty:
            return None

        df = df.reset_index()
        prices = []

        for row in df.to_dict("records"):
            price = self._map_price(symbol, row)

            if filter_timestamp(price.timestamp, start_time, end_time):
                continue

            prices.append(price)

        return prices

    def _map_price(self, symbol, row):
        timestamp=normalise_timestamp(row.get("Datetime", row.get("Date")))

        return Price(symbol=symbol,
                     timestamp=timestamp,

                     open=float(row["Open"]),
                     high=float(row["High"]),
                     low=float(row["Low"]),
                     close=float(row["Close"]),
                     volume=int(row["Volume"]),

                     provider="yahoo")

