export async function getSymbols() {

    const response = await fetch("/api/symbols");

    if (!response.ok)
        throw new Error("Failed to load symbols.");

    return await response.json();

}

export async function getOhlcv(symbol) {

    const response = await fetch(`/api/prices/ohlcv/${symbol}`);

	if (!response.ok)
        throw new Error("Failed to load OHLCV.");

    return await response.json();

}

export async function getConsensus(symbol) {

    const response = await fetch(`/api/recommendations/consensus/${symbol}`);

	if (!response.ok)
        throw new Error("Failed to load consensus.");

    return await response.json();

}

export async function getSentiment(symbol) {

    const response = await fetch(`/api/articles/sentiment/${symbol}`);

	if (!response.ok)
        throw new Error("Failed to load sentiment.");

    return await response.json();

}
