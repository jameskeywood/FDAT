# FDAT

Financial Data Analysis Tool.

## Setup

Create a .env file with FMP_API_KEY populated.

## TODO

- Get rid of run_date and dataset_id; just use cob_date (think about this)
- Add backfill parameter
- Create analysis framework / UI
- Don't burn through API, need some de-duplication service 
- NEED TO HANDLE WHEN CLIENT DOESN'T HAVE DATA FOR TICKER

- ~~Find a better datasource for recommendations~~
- ~~Use OO with inheritance for some of the price/recommendation services~~
- ~~Need some config to define which clients/mappers we are using for price/recs~~
