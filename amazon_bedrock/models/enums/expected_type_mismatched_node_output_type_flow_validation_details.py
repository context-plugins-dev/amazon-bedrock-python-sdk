from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExpectedTypeMismatchedNodeOutputTypeFlowValidationDetails(str, Enum):
    """The expected data type for the node output."""

    STRING = "String"
    NUMBER = "Number"
    BOOLEAN = "Boolean"
    OBJECT = "Object"
    ARRAY = "Array"

    __str__ = str.__str__


ExpectedTypeMismatchedNodeOutputTypeFlowValidationDetailsOrStr: TypeAlias = Annotated[
    ExpectedTypeMismatchedNodeOutputTypeFlowValidationDetails | str,
    open_enum_validator(ExpectedTypeMismatchedNodeOutputTypeFlowValidationDetails),
]
