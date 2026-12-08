from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeFlowNodeInput(str, Enum):
    """Specifies the data type of the input. If the input doesn't match this type at runtime, a validation error will be
    thrown."""

    STRING = "String"
    NUMBER = "Number"
    BOOLEAN = "Boolean"
    OBJECT = "Object"
    ARRAY = "Array"

    __str__ = str.__str__


TypeFlowNodeInputOrStr: TypeAlias = Annotated[TypeFlowNodeInput | str, open_enum_validator(TypeFlowNodeInput)]
