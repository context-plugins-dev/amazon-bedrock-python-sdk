from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OperatorMemoryMetadataFilterExpression(str, Enum):
    """The relationship between the metadata key and value to match when applying the metadata filter."""

    EQUALS_TO = "EQUALS_TO"
    EXISTS = "EXISTS"
    NOT_EXISTS = "NOT_EXISTS"
    BEFORE = "BEFORE"
    AFTER = "AFTER"
    CONTAINS = "CONTAINS"
    GREATER_THAN = "GREATER_THAN"
    GREATER_THAN_OR_EQUALS = "GREATER_THAN_OR_EQUALS"
    LESS_THAN = "LESS_THAN"
    LESS_THAN_OR_EQUALS = "LESS_THAN_OR_EQUALS"

    __str__ = str.__str__


OperatorMemoryMetadataFilterExpressionOrStr: TypeAlias = Annotated[
    OperatorMemoryMetadataFilterExpression | str, open_enum_validator(OperatorMemoryMetadataFilterExpression)
]
