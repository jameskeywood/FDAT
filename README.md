# FDAT

Free Data Analysis Tool.

## Setup

1. Create a `.env` file:
```python
FMP_API_KEY=<apiKey>
NEWS_API_KEY=<apiKey>
FINNHUB_API_KEY=<apiKey>
```

2. Install Python, uv and duckdb. If using Nix, run `nix develop`.

3. Execute `uv sync` then `uv run fdat`.

## Clients

- yfinance: https://uk.finance.yahoo.com/
- FMP: https://site.financialmodelingprep.com/
- NewsAPI: https://newsapi.org/
- Finnhub: https://finnhub.io/

## Diagrams

Please see [the current state and goal state](DIAGRAMS.md).

## External

JIRA: https://jameskeywood.atlassian.net/jira/software/projects/FDAT/summary
