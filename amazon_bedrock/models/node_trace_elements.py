from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .trace_part import TracePart, TracePartDict


class NodeTraceElements(SdkBaseModel):
    """Exactly one member is set."""

    agent_traces: Optional[list[TracePart]] = Field(default=UNSET, alias="agentTraces")
    """Agent trace information for the node execution."""


class NodeTraceElementsDict(TypedDict):
    agent_traces: NotRequired[list[TracePartDict]]
