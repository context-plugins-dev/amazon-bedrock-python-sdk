from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.node_type import NodeTypeOrStr
from .flow_multi_turn_input_content import FlowMultiTurnInputContent, FlowMultiTurnInputContentDict


class FlowMultiTurnInputRequestEvent(SdkBaseModel):
    node_name: str = Field(alias="nodeName")
    """The name of the node in the flow that is requesting the input."""

    node_type: NodeTypeOrStr = Field(alias="nodeType")
    """The type of the node in the flow that is requesting the input."""

    content: FlowMultiTurnInputContent
    """Exactly one member is set."""


class FlowMultiTurnInputRequestEventDict(TypedDict):
    node_name: str
    node_type: NodeTypeOrStr
    content: FlowMultiTurnInputContentDict
