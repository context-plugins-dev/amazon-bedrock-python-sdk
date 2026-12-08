from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OptionalValue(str, Enum):
    """The updated synchronization type value."""

    URL = "URL"

    __str__ = str.__str__


OptionalValueOrStr: TypeAlias = Annotated[OptionalValue | str, open_enum_validator(OptionalValue)]
