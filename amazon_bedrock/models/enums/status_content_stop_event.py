from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusContentStopEvent(str, Enum):
    """The final status of the command execution. Valid values are COMPLETED for successful completion or TIMED_OUT if
    the command exceeded the specified timeout."""

    COMPLETED = "COMPLETED"
    TIMED_OUT = "TIMED_OUT"

    __str__ = str.__str__


StatusContentStopEventOrStr: TypeAlias = Annotated[
    StatusContentStopEvent | str, open_enum_validator(StatusContentStopEvent)
]
