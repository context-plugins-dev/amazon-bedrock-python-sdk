from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .flow_trace import FlowTrace, FlowTraceDict


class FlowTraceEvent(SdkBaseModel):
    trace: FlowTrace
    """Exactly one member is set."""


class FlowTraceEventDict(TypedDict):
    trace: FlowTraceDict
