from pyiceberg.catalog import load_catalog
from pyiceberg.schema import Schema

from pyiceberg.partitioning import PartitionSpec, PartitionField
from pyiceberg.transforms import IdentityTransform

from pathlib import Path

from fdat.ingestion.models.iceberg import IcebergModel
from fdat.ingestion.models.price import Price
from fdat.ingestion.models.recommendation import Recommendation


class IcebergWriter:
    def __init__(self) -> None:
        Path("./data").mkdir(
            parents=True,
            exist_ok=True,
        )

        Path("./data/warehouse").mkdir(
            parents=True,
            exist_ok=True,
        )

        self.catalog = load_catalog(
            "local",
            **{
                "type": "sql",
                "uri": "sqlite:///./data/catalog.db",
                "warehouse": "./data/warehouse"
            }
        )

        self._create_namespace()
        self._create_tables()

    def _create_namespace(self):
        self.catalog.create_namespace_if_not_exists(
            "market"
        )

    def _create_tables(self) -> None:
        self._create_prices_table()
        self._create_recommendations_table()
        #self.create_news_table()

    def _create_prices_table(self) -> None:
        identifier = "market.prices"

        if not self.catalog.table_exists(identifier):
            schema = Price.iceberg_schema()
            partition_spec = self._create_partition_spec(schema)

            self.catalog.create_table(
                identifier=identifier,
                schema=schema,
                partition_spec=partition_spec
            )

    def _create_recommendations_table(self) -> None:
        identifier="market.recommendations"

        if not self.catalog.table_exists(identifier):
            schema = Recommendation.iceberg_schema()
            partition_spec = self._create_partition_spec(schema)

            self.catalog.create_table(
                identifier=identifier,
                schema=schema,
                partition_spec=partition_spec
            )

    def _create_partition_spec(self, schema) -> PartitionSpec:
        symbol_field = schema.find_field("symbol")

        partition_spec = PartitionSpec(
            PartitionField(
                source_id=symbol_field.field_id,
                field_id=1000,
                transform=IdentityTransform(),
                name="symbol"
            )
        )

        return partition_spec

    def write(self, 
              run_date,
              dataset_id,
              table: str,
              models: list[IcebergModel]) -> None:

        # currently doing nothing with run_date + dataset_id

        if not models:
            return None

        iceberg_table = self.catalog.load_table(table)
        model_type = type(models[0])
        iceberg_table.append(model_type.to_arrow(models))
