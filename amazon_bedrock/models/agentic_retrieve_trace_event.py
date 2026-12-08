from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .agentic_retrieve_trace_event_attributes import (
    AgenticRetrieveTraceEventAttributes,
    AgenticRetrieveTraceEventAttributesDict,
)


class AgenticRetrieveTraceEvent(SdkBaseModel):
    id: str
    """The unique identifier of the trace event."""

    timestamp: int
    """The timestamp when the trace event occurred."""

    attributes: AgenticRetrieveTraceEventAttributes


class AgenticRetrieveTraceEventDict(TypedDict):
    id: str
    timestamp: int
    attributes: AgenticRetrieveTraceEventAttributesDict
