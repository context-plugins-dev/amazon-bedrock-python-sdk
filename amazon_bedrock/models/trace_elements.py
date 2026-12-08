from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .trace_part import TracePart, TracePartDict


class TraceElements(SdkBaseModel):
    """Exactly one member is set."""

    agent_traces: Optional[list[TracePart]] = Field(default=UNSET, alias="agentTraces")
    """Agent trace information for the flow execution."""


class TraceElementsDict(TypedDict):
    agent_traces: NotRequired[list[TracePartDict]]
