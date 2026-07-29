from __future__ import annotations

from datetime import date, datetime
from types import UnionType
from typing import ClassVar, get_args, get_origin

import pyarrow as pa
from pydantic import BaseModel

from pyiceberg.schema import Schema
from pyiceberg.types import (
    BooleanType,
    DateType,
    DoubleType,
    LongType,
    NestedField,
    StringType,
    TimestamptzType,
)


class IcebergModel(BaseModel):

    iceberg_types: ClassVar = {
        str: StringType,
        int: LongType,
        float: DoubleType,
        bool: BooleanType,
        date: DateType,
        datetime: TimestamptzType,
    }

    arrow_types: ClassVar = {
        str: pa.string,
        int: pa.int64,
        float: pa.float64,
        bool: pa.bool_,
        date: pa.date32,
        datetime: lambda: pa.timestamp("us", tz="UTC"),
    }

    @classmethod
    def _resolve_annotation(cls, annotation):
        nullable = False
        python_type = annotation

        if get_origin(annotation) in (UnionType, __import__("typing").Union):
            args = [t for t in get_args(annotation) if t is not type(None)]
            python_type = args[0]
            nullable = True

        return python_type, nullable

    @classmethod
    def iceberg_schema(cls) -> Schema:
        fields = []

        for field_id, (name, field) in enumerate(
            cls.model_fields.items(),
            start=1,
        ):
            python_type, nullable = cls._resolve_annotation(field.annotation)

            fields.append(
                NestedField(
                    field_id=field_id,
                    name=name,
                    field_type=cls.iceberg_types[python_type](),
                    required=not nullable,
                )
            )

        return Schema(*fields)

    @classmethod
    def arrow_schema(cls) -> pa.Schema:
        fields = []

        for name, field in cls.model_fields.items():
            python_type, nullable = cls._resolve_annotation(field.annotation)

            fields.append(
                pa.field(
                    name,
                    cls.arrow_types[python_type](),
                    nullable=nullable,
                )
            )

        return pa.schema(fields)

    @classmethod
    def to_arrow(
        cls,
        models: list["IcebergModel"],
    ) -> pa.Table:
        return pa.Table.from_pylist(
            [model.model_dump() for model in models],
            schema=cls.arrow_schema(),
        )
