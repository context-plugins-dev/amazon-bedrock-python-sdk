from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.category import CategoryOrStr
from .enums.type_flow_trace_node_input_field import TypeFlowTraceNodeInputFieldOrStr
from .flow_trace_node_input_content import FlowTraceNodeInputContent, FlowTraceNodeInputContentDict
from .flow_trace_node_input_execution_chain_item import (
    FlowTraceNodeInputExecutionChainItem,
    FlowTraceNodeInputExecutionChainItemDict,
)
from .flow_trace_node_input_source import FlowTraceNodeInputSource, FlowTraceNodeInputSourceDict


class FlowTraceNodeInputField(SdkBaseModel):
    node_input_name: str = Field(alias="nodeInputName")
    """The name of the node input."""

    content: FlowTraceNodeInputContent
    """Exactly one member is set."""

    source: Optional[FlowTraceNodeInputSource] = UNSET
    type_: Optional[TypeFlowTraceNodeInputFieldOrStr] = Field(default=UNSET, alias="type")
    """The data type of the input field for compatibility validation."""

    category: Optional[CategoryOrStr] = UNSET
    """The category of the input field."""

    execution_chain: Optional[list[FlowTraceNodeInputExecutionChainItem]] = Field(default=UNSET, alias="executionChain")
    """The execution path through nested nodes like iterators and loops."""


class FlowTraceNodeInputFieldDict(TypedDict):
    node_input_name: str
    content: FlowTraceNodeInputContentDict
    source: NotRequired[FlowTraceNodeInputSourceDict]
    type_: NotRequired[TypeFlowTraceNodeInputFieldOrStr]
    category: NotRequired[CategoryOrStr]
    execution_chain: NotRequired[list[FlowTraceNodeInputExecutionChainItemDict]]
