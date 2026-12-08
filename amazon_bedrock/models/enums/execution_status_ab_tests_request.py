from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExecutionStatusAbTestsRequest(str, Enum):
    """The updated execution status to enable or disable the A/B test."""

    PAUSED = "PAUSED"
    RUNNING = "RUNNING"
    STOPPED = "STOPPED"
    NOT_STARTED = "NOT_STARTED"

    __str__ = str.__str__


ExecutionStatusAbTestsRequestOrStr: TypeAlias = Annotated[
    ExecutionStatusAbTestsRequest | str, open_enum_validator(ExecutionStatusAbTestsRequest)
]
