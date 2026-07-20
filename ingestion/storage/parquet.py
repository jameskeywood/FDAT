from pathlib import Path
from datetime import date


class ParquetStore:
    def __init__(self, base_path: str):
        self.base_path = Path(base_path)


    def save(self, run_date, dataset_id, df):
        symbol = df["symbol"].iloc[0]

        partition_path = (
            self.base_path
            / f"run_date={run_date}"
            / f"symbol={symbol}"
        )

        partition_path.mkdir(parents=True, exist_ok=True)
 
        file_path = partition_path / f"{dataset_id}.parquet"

        df.to_parquet(file_path, engine="pyarrow", index=False)


