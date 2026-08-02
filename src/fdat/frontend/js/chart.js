let chart;

let candlestickSeries;
let sentimentSeries;
let consensusSeries;

export function initialiseChart(container) {

    chart = LightweightCharts.createChart(container, {

        width: container.clientWidth,
        height: container.clientHeight,

        layout: {
            background: {
                color: "#ffffff"
            },
            textColor: "#222",

            panes: {
                enableResize: true
            }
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
        LightweightCharts.CandlestickSeries,
        {},
        0
    );

    sentimentSeries = chart.addSeries(
        LightweightCharts.LineSeries,
        {
            color: "#1976d2",
            lineWidth: 2
        },
        1
    );

    consensusSeries = chart.addSeries(
        LightweightCharts.LineSeries,
        {
            color: "#d32f2f",
            lineWidth: 2
        },
        2
    );

	chart.panes()[0].setStretchFactor(0.6);
	chart.panes()[1].setStretchFactor(0.2);
	chart.panes()[2].setStretchFactor(0.2);

    window.addEventListener("resize", () => {

        chart.resize(
            container.clientWidth,
            container.clientHeight
        );

    });

}

export function updatePrice(ohlcv) {

    candlestickSeries.setData(

        ohlcv.map(bar => ({

            time: Math.floor(new Date(bar.timestamp).getTime() / 1000),

            open: bar.open,
            high: bar.high,
            low: bar.low,
            close: bar.close

        }))

    );

    chart.timeScale().fitContent();

}

/* no buckets causes issues with rendering, duplicate timestamps
export function updateSentiment(sentiment) {

    sentimentSeries.setData(

        sentiment.map(item => ({

            time: Math.floor(new Date(item.timestamp).getTime() / 1000),

            value: item.sentiment

        }))

    );

}
*/

export function updateSentiment(sentiment) {

    const buckets = new Map();

    for (const item of sentiment) {

        const time = Math.floor(new Date(item.timestamp).getTime() / 1000);
        const bucket = Math.floor(time / 600) * 600;

        const current = buckets.get(bucket) ?? { sum: 0, count: 0 };

        current.sum += item.sentiment;
        current.count++;

        buckets.set(bucket, current);
    }

    sentimentSeries.setData(
        [...buckets].map(([time, { sum, count }]) => ({
            time,
            value: sum / count
        }))
    );

}

export function updateConsensus(consensus) {

    consensusSeries.setData(

        consensus.map(item => ({

            time: Math.floor(new Date(item.timestamp).getTime() / 1000),

            value: item.consensus

        }))

    );

}
