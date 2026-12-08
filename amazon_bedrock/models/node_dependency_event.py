from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .node_trace_elements import NodeTraceElements, NodeTraceElementsDict


class NodeDependencyEvent(SdkBaseModel):
    node_name: str = Field(alias="nodeName")
    """The name of the node that generated the dependency trace."""

    timestamp: RFC3339DateTime
    """The date and time that the dependency trace was generated."""

    trace_elements: NodeTraceElements = Field(alias="traceElements")
    """Exactly one member is set."""


class NodeDependencyEventDict(TypedDict):
    node_name: str
    timestamp: RFC3339DateTime
    trace_elements: NodeTraceElementsDict
