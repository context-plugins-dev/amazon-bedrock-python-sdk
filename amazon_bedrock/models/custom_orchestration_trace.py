from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_orchestration_trace_event import CustomOrchestrationTraceEvent, CustomOrchestrationTraceEventDict


class CustomOrchestrationTrace(SdkBaseModel):
    trace_id: Optional[str] = Field(default=UNSET, alias="traceId")
    """The unique identifier of the trace."""

    event: Optional[CustomOrchestrationTraceEvent] = UNSET


class CustomOrchestrationTraceDict(TypedDict):
    trace_id: NotRequired[str]
    event: NotRequired[CustomOrchestrationTraceEventDict]
