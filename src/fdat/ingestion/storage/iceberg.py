from pyiceberg.catalog import load_catalog
from pyiceberg.schema import Schema

from pyiceberg.partitioning import PartitionSpec, PartitionField
from pyiceberg.transforms import IdentityTransform

from pathlib import Path

from fdat.ingestion.models.iceberg import IcebergModel
from fdat.ingestion.models.price import Price
from fdat.ingestion.models.recommendation import Recommendation
from fdat.ingestion.models.article import Article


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

        self._create_namespaces()
        self._create_tables()


    def _create_namespaces(self):
        self._create_namespace("market")
        self._create_namespace("news")


    def _create_namespace(self, namespace):
        self.catalog.create_namespace_if_not_exists(namespace)


    def _create_tables(self) -> None:
        self._create_table("market.prices", Price)
        self._create_table("market.recommendations", Recommendation)
        self._create_table("news.articles", Article)

    
    def _create_table(self, identifier, model) -> None:
        if not self.catalog.table_exists(identifier):
            schema = model.iceberg_schema()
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
              table: str,
              models: list[IcebergModel]) -> None:

        if not models:
            return None

        iceberg_table = self.catalog.load_table(table)
        model_type = type(models[0])
        iceberg_table.append(model_type.to_arrow(models))
