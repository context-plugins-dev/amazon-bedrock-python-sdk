from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .flow_trace_node_input_field import FlowTraceNodeInputField, FlowTraceNodeInputFieldDict


class FlowTraceNodeInputEvent(SdkBaseModel):
    node_name: str = Field(alias="nodeName")
    """The name of the node that received the input."""

    timestamp: RFC3339DateTime
    """The date and time that the trace was returned."""

    fields: list[FlowTraceNodeInputField]
    """An array of objects containing information about each field in the input."""


class FlowTraceNodeInputEventDict(TypedDict):
    node_name: str
    timestamp: RFC3339DateTime
    fields: list[FlowTraceNodeInputFieldDict]
