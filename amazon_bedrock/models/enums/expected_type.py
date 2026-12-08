from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExpectedType(str, Enum):
    """The expected data type for the node input."""

    STRING = "String"
    NUMBER = "Number"
    BOOLEAN = "Boolean"
    OBJECT = "Object"
    ARRAY = "Array"

    __str__ = str.__str__


ExpectedTypeOrStr: TypeAlias = Annotated[ExpectedType | str, open_enum_validator(ExpectedType)]
