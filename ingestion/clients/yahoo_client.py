import yfinance as yf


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
        interval: str = "1d"):

        ticker = yf.Ticker(symbol)

        df = ticker.history(start=start, end=end, interval=interval)

        if df.empty:
            return None

        df["source"] = "yahoo"

        return df


    def fetch_recommendation(self, symbol: str):
        ticker = yf.Ticker(symbol)
        df = ticker.recommendations
        df = df[df["period"] == "0m"].copy()

        if df.empty:
            return None

        df["source"] = "yahoo"

        return df

