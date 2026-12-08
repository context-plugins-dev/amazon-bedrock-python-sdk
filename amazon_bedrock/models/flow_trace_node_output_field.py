from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_flow_trace_node_output_field import TypeFlowTraceNodeOutputFieldOrStr
from .flow_trace_node_output_content import FlowTraceNodeOutputContent, FlowTraceNodeOutputContentDict
from .flow_trace_node_output_next import FlowTraceNodeOutputNext, FlowTraceNodeOutputNextDict


class FlowTraceNodeOutputField(SdkBaseModel):
    node_output_name: str = Field(alias="nodeOutputName")
    """The name of the node output."""

    content: FlowTraceNodeOutputContent
    """Exactly one member is set."""

    next: Optional[list[FlowTraceNodeOutputNext]] = UNSET
    """The next node that receives output data from this field."""

    type_: Optional[TypeFlowTraceNodeOutputFieldOrStr] = Field(default=UNSET, alias="type")
    """The data type of the output field for compatibility validation."""


class FlowTraceNodeOutputFieldDict(TypedDict):
    node_output_name: str
    content: FlowTraceNodeOutputContentDict
    next: NotRequired[list[FlowTraceNodeOutputNextDict]]
    type_: NotRequired[TypeFlowTraceNodeOutputFieldOrStr]
