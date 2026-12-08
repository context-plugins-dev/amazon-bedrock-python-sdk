from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .flow_execution_event import FlowExecutionEvent, FlowExecutionEventDict


class ListFlowExecutionEventsResponse(SdkBaseModel):
    flow_execution_events: list[FlowExecutionEvent] = Field(alias="flowExecutionEvents")
    """A list of events that occurred during the flow execution. Events can include node inputs and outputs, flow inputs
    and outputs, condition results, and failure events."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to retrieve the next set of results. This value is returned if more results are available."""


class ListFlowExecutionEventsResponseDict(TypedDict):
    flow_execution_events: list[FlowExecutionEventDict]
    next_token: NotRequired[str]
