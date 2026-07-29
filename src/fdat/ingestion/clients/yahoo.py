import yfinance as yf
from datetime import datetime, UTC
from dateutil.relativedelta import relativedelta

from fdat.ingestion.models.price import Price
from fdat.ingestion.models.recommendation import Recommendation


class YahooFinanceClient:
    def get_last_available_trading_day(self, symbol: str) -> str:
        ticker = yf.Ticker(symbol)

        df = ticker.history(period="10d", interval="1d")

        if df.empty:
            return None

        last_timestamp = df.index[-1]

        return last_timestamp.strftime("%Y-%m-%d")


    def fetch_price(
        self,
        symbol: str,
        start: str | None = None,
        end: str | None = None,
        interval: str = "1d") -> list[Price] | None:

        ticker = yf.Ticker(symbol)

        df = ticker.history(start=start, end=end, interval=interval)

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
                     timestamp=row["Date"].tz_convert("UTC"),

                     open=float(row["Open"]),
                     high=float(row["High"]),
                     low=float(row["Low"]),
                     close=float(row["Close"]),
                     volume=int(row["Volume"]),

                     provider="yahoo")

    def fetch_recommendation(self,
                             symbol: str,
                             limit: int = 4,
                             interval: str = "1mo") -> list[Recommendation] | None:

        ticker = yf.Ticker(symbol)
        df = ticker.recommendations

        if df.empty:
            return None
        
        # limit doesn't work in Yahoo API
        # so implement it ourselves, provides 4 months
        df = df.head(min(limit, 4))

        recommendations = []

        for row in df.to_dict("records"):
            recommendations.append(
                    self._map_recommendation(symbol, row)
            )

        return recommendations

    def _map_recommendation(self, symbol, row):
        # calculate date based on period
        months=abs(int(row["period"].replace("m", "")))
        recommendation_date = datetime.now(UTC) - relativedelta(months=months)

        return Recommendation(symbol=symbol,
                              timestamp=recommendation_date,

                              strongBuy=int(row["strongBuy"]),
                              buy=int(row["buy"]),
                              hold=int(row["hold"]),
                              sell=int(row["sell"]),
                              strongSell=int(row["strongSell"]),

                              provider="yahoo")

