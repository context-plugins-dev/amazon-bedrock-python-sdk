from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.node_type_flow_output_event import NodeTypeFlowOutputEventOrStr
from .flow_output_content import FlowOutputContent, FlowOutputContentDict


class FlowOutputEvent(SdkBaseModel):
    node_name: str = Field(alias="nodeName")
    """The name of the flow output node that the output is from."""

    node_type: NodeTypeFlowOutputEventOrStr = Field(alias="nodeType")
    """The type of the node that the output is from."""

    content: FlowOutputContent
    """Exactly one member is set."""


class FlowOutputEventDict(TypedDict):
    node_name: str
    node_type: NodeTypeFlowOutputEventOrStr
    content: FlowOutputContentDict
