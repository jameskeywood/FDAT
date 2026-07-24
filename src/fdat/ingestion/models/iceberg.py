from __future__ import annotations

from datetime import date, datetime
from typing import get_args, get_origin

import pandas as pd
import pyarrow as pa

from pydantic import BaseModel

from pyiceberg.schema import Schema
from pyiceberg.types import (
    NestedField,
    StringType,
    LongType,
    DoubleType,
    BooleanType,
    DateType,
    TimestamptzType,
)

from typing import ClassVar


class IcebergModel(BaseModel):

    iceberg_types: ClassVar[dict] = {
        str: StringType,
        int: LongType,
        float: DoubleType,
        bool: BooleanType,
        date: DateType,
        datetime: TimestamptzType,
    }

    @classmethod
    def iceberg_schema(cls) -> Schema:
        fields = []

        for id, (name, field) in enumerate(
            cls.model_fields.items(),
            start=1,
        ):
            python_type = field.annotation

            fields.append(
                NestedField(
                    id,
                    name,
                    cls.iceberg_types[python_type](),
                )
            )

        return Schema(*fields)

    @classmethod
    def to_arrow(
        cls,
        models: list[IcebergModel],
    ) -> pa.Table:
        return pa.Table.from_pylist(
            [
                model.model_dump()
                for model in models
            ]
        )

