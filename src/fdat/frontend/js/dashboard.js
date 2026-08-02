import {
    getOhlcv,
    getSentiment,
    getConsensus,
    getSymbols
} from "./api.js";

import {
    initialiseChart,
    updatePrice,
    updateSentiment,
    updateConsensus
} from "./chart.js";

async function loadSymbols() {

    const select = document.getElementById("symbol");

    const response = await getSymbols();

    for (const item of response.symbols) {

        const option = document.createElement("option");

        option.value = item.symbol;
        option.textContent = item.symbol;

        select.appendChild(option);

    }

}

async function loadSymbol() {

    const symbol = document.getElementById("symbol").value;

    if (!symbol)
        return;

    const [ohlcv, sentiment, consensus] = await Promise.all([

        getOhlcv(symbol),
        getSentiment(symbol),
        getConsensus(symbol)

    ]);

    updatePrice(ohlcv.ohlcv);
    updateSentiment(sentiment.sentiment);
    updateConsensus(consensus.consensus);

}

async function main() {

    initialiseChart(
        document.getElementById("chart")
    );

    await loadSymbols();

    document
        .getElementById("symbol")
        .addEventListener("change", loadSymbol);

}

main();
