import { getOhlcv, getSymbols } from "./api.js";
import { initialiseChart, updateChart } from "./chart.js";

async function loadSymbols() {

    const select = document.getElementById("symbol");

    const response = await getSymbols();

	console.log(response)

    for (const item of response.symbols) {

        const option = document.createElement("option");

        option.value = item.symbol;
        option.textContent = item.symbol;

        select.appendChild(option);

    }

}

async function loadChart() {

    const symbol = document.getElementById("symbol").value;

    if (!symbol)
        return;

    const response = await getOhlcv(symbol);

    updateChart(response.ohlcv);

}

async function main() {

    initialiseChart(document.getElementById("chart"));

    await loadSymbols();

    document
        .getElementById("symbol")
        .addEventListener("change", loadChart);

}

main();
