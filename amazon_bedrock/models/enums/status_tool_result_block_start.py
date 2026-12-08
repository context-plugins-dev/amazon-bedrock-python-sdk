from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusToolResultBlockStart(str, Enum):
    """The status of the tool result block."""

    SUCCESS = "success"
    ERROR = "error"

    __str__ = str.__str__


StatusToolResultBlockStartOrStr: TypeAlias = Annotated[
    StatusToolResultBlockStart | str, open_enum_validator(StatusToolResultBlockStart)
]
