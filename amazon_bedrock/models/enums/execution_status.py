from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExecutionStatus(str, Enum):
    """The execution status of the A/B test."""

    PAUSED = "PAUSED"
    RUNNING = "RUNNING"
    STOPPED = "STOPPED"
    NOT_STARTED = "NOT_STARTED"

    __str__ = str.__str__


ExecutionStatusOrStr: TypeAlias = Annotated[ExecutionStatus | str, open_enum_validator(ExecutionStatus)]
