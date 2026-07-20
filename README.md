# FDAT

Free Data Analysis Tool.

## Setup

Create a .env file with FMP_API_KEY populated.

## TODO

- Get rid of run_date and dataset_id; just use cob_date (think about this)
- Add backfill parameter, or headless mode
- Create analysis framework / UI
- Don't burn through API, need some de-duplication service 
- Handle the case where the client doesn't have data for particular ticker
- Normalise between price timestamps and recommendation dates
- Try and use a singular IcebergWriter object, avoid defaulting log spam
- Use UV to package project, nix can simply provide Python, UV, duckdb

- ~~Find a better datasource for recommendations~~
- ~~Use OO with inheritance for some of the price/recommendation services~~
- ~~Need some config to define which clients/mappers we are using for price/recs~~
