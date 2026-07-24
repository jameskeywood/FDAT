from pathlib import Path
import logging

import matplotlib.pyplot as plt
import mplfinance as mpf
import pandas as pd

from fdat.analysis.math.recommendation import get_analyst_consensus_score


logger = logging.getLogger(__name__)


def plot_price(symbol: str, df: pd.DataFrame, output: str):
    logger.info(f"Creating graph for {symbol} from {len(df)} rows")

    df = df.sort_values("timestamp")

    fig, ax = plt.subplots(figsize=(10, 5))

    ax.plot(df["timestamp"], df["close"])
    ax.set_title(f"{symbol} Price")
    ax.set_xlabel("Time")
    ax.set_ylabel("Price")

    fig.tight_layout()

    Path(output).parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output)
    plt.close(fig)


def plot_price_and_analyst_consensus(
    symbol: str,
    price_df: pd.DataFrame,
    recommendation_df: pd.DataFrame,
    output: str,
):
    logger.info(f"Creating graph for {symbol}")

    prices = price_df.copy().sort_values("timestamp")
    recommendations = recommendation_df.copy().sort_values("timestamp")

    recommendations["score"] = recommendations.apply(
        lambda r: get_analyst_consensus_score(
            r["strongBuy"],
            r["buy"],
            r["hold"],
            r["sell"],
            r["strongSell"],
        ),
        axis=1,
    )

    prices = pd.merge_asof(
        prices,
        recommendations[["timestamp", "score"]],
        on="timestamp",
        direction="backward",
    )

    prices = prices.set_index("timestamp")

    custom_style = mpf.make_mpf_style(
        base_mpf_style="yahoo",
        y_on_right=False,
    )

    consensus = mpf.make_addplot(
        prices["score"],
        secondary_y=True,
        ylim=(1, 5),
        ylabel="Consensus score",
        color="royalblue",
        width=2,
    )

    Path(output).parent.mkdir(parents=True, exist_ok=True)

    mpf.plot(
        prices,
        type="candle",
        style=custom_style,
        addplot=consensus,
        title=f"\n{symbol} Price & Analyst Consensus",
        ylabel="Price ($)",
        figsize=(12, 7),
        tight_layout=True,
        savefig=output,
    )
