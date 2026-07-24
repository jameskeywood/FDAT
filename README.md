# FDAT

Free Data Analysis Tool.

## Setup

1. Create a .env file with FMP_API_KEY populated.

2. Install Python, uv and duckdb. If using Nix, run `nix develop`.

3. Execute `uv sync` then `uv run fdat`

## TODO

- Add backfill parameter, or headless mode
- Create analysis framework / UI
- Don't burn through API, need some de-duplication service 
- Handle the case where the client doesn't have data for particular ticker
- Work out what to do with run_date and dataset_id
- Stop the "Defaulting to PyArrow FileIO" log spam
- Split up main.py

- ~~Use UV to package project, nix can simply provide Python, UV, duckdb~~
- ~~Partition the iceberg tables, just on "symbol" for now~~
- ~~Use a singular IcebergWriter object~~
- ~~Normalise between price timestamps and recommendation dates~~
- ~~Find a better datasource for recommendations~~
- ~~Use OO with inheritance for some of the price/recommendation services~~
- ~~Need some config to define which clients/mappers we are using for price/recs~~
