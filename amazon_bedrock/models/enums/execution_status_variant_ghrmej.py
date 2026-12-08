from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExecutionStatusVariantGhrmej(str, Enum):
    """The execution status indicating whether the A/B test is currently running."""

    PAUSED = "PAUSED"
    RUNNING = "RUNNING"
    STOPPED = "STOPPED"
    NOT_STARTED = "NOT_STARTED"

    __str__ = str.__str__


ExecutionStatusVariantGhrmejOrStr: TypeAlias = Annotated[
    ExecutionStatusVariantGhrmej | str, open_enum_validator(ExecutionStatusVariantGhrmej)
]
