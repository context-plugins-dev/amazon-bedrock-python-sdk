from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeParameterDetail(str, Enum):
    """The data type of the parameter."""

    STRING = "string"
    NUMBER = "number"
    INTEGER = "integer"
    BOOLEAN = "boolean"
    ARRAY = "array"

    __str__ = str.__str__


TypeParameterDetailOrStr: TypeAlias = Annotated[TypeParameterDetail | str, open_enum_validator(TypeParameterDetail)]
