from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Error(str, Enum):
    """The error code for the type of error that occurred."""

    EXECUTION_TIMED_OUT = "ExecutionTimedOut"

    __str__ = str.__str__


ErrorOrStr: TypeAlias = Annotated[Error | str, open_enum_validator(Error)]
