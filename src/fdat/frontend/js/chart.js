let chart;
let candlestickSeries;

export function initialiseChart(container) {

    chart = LightweightCharts.createChart(container, {

        width: container.clientWidth,
        height: container.clientHeight,	

        layout: {
            background: {
                color: "#ffffff"
            },
            textColor: "#222"
        },

        grid: {
            vertLines: {
                color: "#eeeeee"
            },
            horzLines: {
                color: "#eeeeee"
            }
        },

        rightPriceScale: {
            borderColor: "#cccccc"
        },

        timeScale: {
            borderColor: "#cccccc",
			timeVisible: true,
			secondsVisible: false
        },

		localization: {
			locale: "en-GB"
		}

    });

	candlestickSeries = chart.addSeries(
    	LightweightCharts.CandlestickSeries
	);

    window.addEventListener("resize", () => {

        chart.applyOptions({
            width: container.clientWidth,
            height: container.clientHeight
        });

    });

}

export function updateChart(ohlcv) {

    const data = ohlcv.map(bar => ({

        time: Math.floor(Date.parse(bar.timestamp) / 1000),

        open: bar.open,
        high: bar.high,
        low: bar.low,
        close: bar.close

    }));

    candlestickSeries.setData(data);

    chart.timeScale().fitContent();

}
