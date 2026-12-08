from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeFlowNodeOutput(str, Enum):
    """The data type of the output. If the output doesn't match this type at runtime, a validation error will be
    thrown."""

    STRING = "String"
    NUMBER = "Number"
    BOOLEAN = "Boolean"
    OBJECT = "Object"
    ARRAY = "Array"

    __str__ = str.__str__


TypeFlowNodeOutputOrStr: TypeAlias = Annotated[TypeFlowNodeOutput | str, open_enum_validator(TypeFlowNodeOutput)]
