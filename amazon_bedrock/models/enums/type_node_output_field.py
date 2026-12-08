from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeNodeOutputField(str, Enum):
    """The data type of the output field for compatibility validation."""

    STRING = "String"
    NUMBER = "Number"
    BOOLEAN = "Boolean"
    OBJECT = "Object"
    ARRAY = "Array"

    __str__ = str.__str__


TypeNodeOutputFieldOrStr: TypeAlias = Annotated[TypeNodeOutputField | str, open_enum_validator(TypeNodeOutputField)]
