from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Messages(str, Enum):
    """Selective guarding mode for user messages."""

    SELECTIVE = "SELECTIVE"
    COMPREHENSIVE = "COMPREHENSIVE"

    __str__ = str.__str__


MessagesOrStr: TypeAlias = Annotated[Messages | str, open_enum_validator(Messages)]
