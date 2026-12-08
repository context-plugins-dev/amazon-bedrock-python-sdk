from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .flow_connection import FlowConnection, FlowConnectionDict
from .flow_node import FlowNode, FlowNodeDict


class FlowDefinition(SdkBaseModel):
    nodes: Optional[list[FlowNode]] = UNSET
    """An array of node definitions in the flow."""

    connections: Optional[list[FlowConnection]] = UNSET
    """An array of connection definitions in the flow."""


class FlowDefinitionDict(TypedDict):
    nodes: NotRequired[list[FlowNodeDict]]
    connections: NotRequired[list[FlowConnectionDict]]
