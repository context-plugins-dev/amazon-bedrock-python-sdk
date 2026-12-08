from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusStopFlowExecutionResponse(str, Enum):
    """The updated status of the flow execution after the stop request. This will typically be ABORTED if the execution
    was successfully stopped."""

    RUNNING = "Running"
    SUCCEEDED = "Succeeded"
    FAILED = "Failed"
    TIMED_OUT = "TimedOut"
    ABORTED = "Aborted"

    __str__ = str.__str__


StatusStopFlowExecutionResponseOrStr: TypeAlias = Annotated[
    StatusStopFlowExecutionResponse | str, open_enum_validator(StatusStopFlowExecutionResponse)
]
