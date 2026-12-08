from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OperatorAmazonBedrockOperationsApi(str, Enum):
    """The relationship that the metadata key and value must have for a memory record to match."""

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


OperatorAmazonBedrockOperationsApiOrStr: TypeAlias = Annotated[
    OperatorAmazonBedrockOperationsApi | str, open_enum_validator(OperatorAmazonBedrockOperationsApi)
]
