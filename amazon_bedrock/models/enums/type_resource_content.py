from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeResourceContent(str, Enum):
    """The type of resource content."""

    TEXT = "text"
    BLOB = "blob"

    __str__ = str.__str__


TypeResourceContentOrStr: TypeAlias = Annotated[TypeResourceContent | str, open_enum_validator(TypeResourceContent)]
