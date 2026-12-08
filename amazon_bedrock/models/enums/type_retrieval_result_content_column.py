from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeRetrievalResultContentColumn(str, Enum):
    """The data type of the value."""

    BLOB = "BLOB"
    BOOLEAN = "BOOLEAN"
    DOUBLE = "DOUBLE"
    NULL = "NULL"
    LONG = "LONG"
    STRING = "STRING"

    __str__ = str.__str__


TypeRetrievalResultContentColumnOrStr: TypeAlias = Annotated[
    TypeRetrievalResultContentColumn | str, open_enum_validator(TypeRetrievalResultContentColumn)
]
