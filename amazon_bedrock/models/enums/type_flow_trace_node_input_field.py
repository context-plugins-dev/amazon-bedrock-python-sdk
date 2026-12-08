from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeFlowTraceNodeInputField(str, Enum):
    """The data type of the input field for compatibility validation."""

    STRING = "String"
    NUMBER = "Number"
    BOOLEAN = "Boolean"
    OBJECT = "Object"
    ARRAY = "Array"

    __str__ = str.__str__


TypeFlowTraceNodeInputFieldOrStr: TypeAlias = Annotated[
    TypeFlowTraceNodeInputField | str, open_enum_validator(TypeFlowTraceNodeInputField)
]
