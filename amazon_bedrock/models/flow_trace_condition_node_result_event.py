from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .flow_trace_condition import FlowTraceCondition, FlowTraceConditionDict


class FlowTraceConditionNodeResultEvent(SdkBaseModel):
    node_name: str = Field(alias="nodeName")
    """The name of the condition node."""

    timestamp: RFC3339DateTime
    """The date and time that the trace was returned."""

    satisfied_conditions: list[FlowTraceCondition] = Field(alias="satisfiedConditions")
    """An array of objects containing information about the conditions that were satisfied."""


class FlowTraceConditionNodeResultEventDict(TypedDict):
    node_name: str
    timestamp: RFC3339DateTime
    satisfied_conditions: list[FlowTraceConditionDict]
