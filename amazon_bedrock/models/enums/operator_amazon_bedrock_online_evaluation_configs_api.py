from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OperatorAmazonBedrockOnlineEvaluationConfigsApi(str, Enum):
    """The comparison operator to use for filtering."""

    EQUALS = "Equals"
    NOT_EQUALS = "NotEquals"
    GREATER_THAN = "GreaterThan"
    LESS_THAN = "LessThan"
    GREATER_THAN_OR_EQUAL = "GreaterThanOrEqual"
    LESS_THAN_OR_EQUAL = "LessThanOrEqual"
    CONTAINS = "Contains"
    NOT_CONTAINS = "NotContains"

    __str__ = str.__str__


OperatorAmazonBedrockOnlineEvaluationConfigsApiOrStr: TypeAlias = Annotated[
    OperatorAmazonBedrockOnlineEvaluationConfigsApi | str,
    open_enum_validator(OperatorAmazonBedrockOnlineEvaluationConfigsApi),
]
