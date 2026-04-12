import matplotlib.pyplot as plt
import logging


logger = logging.getLogger(__name__)


def plot_price(symbol: str, df, output: str | None = None):
    logger.info(f"Creating graph for {symbol} from {len(df)} rows")

    plt.figure()

    plt.plot(df["timestamp"], df["close"])
    plt.title(f"{symbol} Price")
    plt.xlabel("Time")
    plt.ylabel("Price")

    plt.tight_layout()

    if output:
        plt.savefig(output)
    else:
        plt.show()

