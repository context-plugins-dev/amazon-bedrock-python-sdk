from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeIndexedKey(str, Enum):
    """The data type of the indexed key."""

    STRING = "STRING"
    STRINGLIST = "STRINGLIST"
    NUMBER = "NUMBER"

    __str__ = str.__str__


TypeIndexedKeyOrStr: TypeAlias = Annotated[TypeIndexedKey | str, open_enum_validator(TypeIndexedKey)]
