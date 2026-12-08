from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_flow_trace_node_input_execution_chain_item import TypeFlowTraceNodeInputExecutionChainItemOrStr


class FlowTraceNodeInputExecutionChainItem(SdkBaseModel):
    node_name: str = Field(alias="nodeName")
    """The name of the node in the execution chain."""

    index: Optional[int] = UNSET
    """The index position of this item in the execution chain."""

    type_: TypeFlowTraceNodeInputExecutionChainItemOrStr = Field(alias="type")
    """The type of execution chain item. Supported values are Iterator and Loop."""


class FlowTraceNodeInputExecutionChainItemDict(TypedDict):
    node_name: str
    index: NotRequired[int]
    type_: TypeFlowTraceNodeInputExecutionChainItemOrStr
