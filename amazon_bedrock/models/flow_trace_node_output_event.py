from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .flow_trace_node_output_field import FlowTraceNodeOutputField, FlowTraceNodeOutputFieldDict


class FlowTraceNodeOutputEvent(SdkBaseModel):
    node_name: str = Field(alias="nodeName")
    """The name of the node that yielded the output."""

    timestamp: RFC3339DateTime
    """The date and time that the trace was returned."""

    fields: list[FlowTraceNodeOutputField]
    """An array of objects containing information about each field in the output."""


class FlowTraceNodeOutputEventDict(TypedDict):
    node_name: str
    timestamp: RFC3339DateTime
    fields: list[FlowTraceNodeOutputFieldDict]
