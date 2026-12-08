from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAlwaysfalse(str, Enum):
    """The category of the detected logical issue, such as statements that are always true or always false."""

    ALWAYS_FALSE = "ALWAYS_FALSE"
    ALWAYS_TRUE = "ALWAYS_TRUE"

    __str__ = str.__str__


TypeAlwaysfalseOrStr: TypeAlias = Annotated[TypeAlwaysfalse | str, open_enum_validator(TypeAlwaysfalse)]
