from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .trace_elements import TraceElements, TraceElementsDict


class FlowTraceDependencyEvent(SdkBaseModel):
    node_name: str = Field(alias="nodeName")
    """The name of the node that generated the dependency trace."""

    timestamp: RFC3339DateTime
    """The date and time that the dependency trace was generated."""

    trace_elements: TraceElements = Field(alias="traceElements")
    """Exactly one member is set."""


class FlowTraceDependencyEventDict(TypedDict):
    node_name: str
    timestamp: RFC3339DateTime
    trace_elements: TraceElementsDict
