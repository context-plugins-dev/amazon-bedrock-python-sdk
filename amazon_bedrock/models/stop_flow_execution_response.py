from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_stop_flow_execution_response import StatusStopFlowExecutionResponseOrStr


class StopFlowExecutionResponse(SdkBaseModel):
    execution_arn: Optional[str] = Field(default=UNSET, alias="executionArn")
    """The Amazon Resource Name (ARN) that uniquely identifies the flow execution that was stopped."""

    status: StatusStopFlowExecutionResponseOrStr
    """The updated status of the flow execution after the stop request. This will typically be ABORTED if the execution
    was successfully stopped."""


class StopFlowExecutionResponseDict(TypedDict):
    execution_arn: NotRequired[str]
    status: StatusStopFlowExecutionResponseOrStr
