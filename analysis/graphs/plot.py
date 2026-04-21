from analysis.math.recommendation import get_analyst_consensus_score

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import mplfinance as mpf
import logging


logger = logging.getLogger(__name__)


def plot_price(symbol: str, df, output: str):
    logger.info(f"Creating graph for {symbol} from {len(df)} rows")

    fig, ax = plt.subplots()

    ax.plot(df["date"], df["close"])
    ax.set_title(f"{symbol} Price")
    ax.set_xlabel("Time")
    ax.set_ylabel("Price")

    fig.tight_layout()

    path = Path(output)
    path.parent.mkdir(parents=True, exist_ok=True)

    fig.savefig(output)
    plt.close(fig)


def plot_price_and_analyst_consensus(symbol: str, price_df: pd.DataFrame, recommendation_df: pd.DataFrame, output: str):
    df = price_df.copy()
    df["date"] = pd.to_datetime(df["date"]).dt.normalize()
    df = df.set_index("date")

    rec = recommendation_df.copy()
    rec["date"] = pd.to_datetime(rec["date"]).dt.normalize()

    rec["score"] = rec.apply(
        lambda r: get_analyst_consensus_score(r["strong_buy"], r["buy"], r["hold"], r["sell"], r["strong_sell"]),
        axis=1
    )

    df = pd.merge_asof(df.sort_index(), rec.sort_values("date")[["date", "score"]], left_index=True, right_on="date", direction="backward").set_index("date")

    custom_style = mpf.make_mpf_style(base_mpf_style='yahoo', y_on_right=False)

    ap = mpf.make_addplot(
        df["score"],
        secondary_y=True,
        ylim=(1, 5),
        ylabel="Consensus score",
        color="royalblue",
        width=2
    )

    Path(output).parent.mkdir(parents=True, exist_ok=True)

    mpf.plot(
        df,
        type="candle",
        style=custom_style,
        addplot=ap,
        title=f"\n{symbol} Price & Analyst Consensus",
        ylabel="Price ($)",
        figsize=(12, 7),
        tight_layout=True,
        savefig=output
    )

