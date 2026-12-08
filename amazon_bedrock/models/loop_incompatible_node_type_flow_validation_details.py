from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.incompatible_node_type import IncompatibleNodeTypeOrStr


class LoopIncompatibleNodeTypeFlowValidationDetails(SdkBaseModel):
    node: str
    """The Loop container node that contains an incompatible node."""

    incompatible_node_type: IncompatibleNodeTypeOrStr = Field(alias="incompatibleNodeType")
    """The node type of the incompatible node in the DoWhile loop. Some node types, like a condition node, aren't
    allowed in a DoWhile loop."""

    incompatible_node_name: str = Field(alias="incompatibleNodeName")
    """The node that's incompatible in the DoWhile loop."""


class LoopIncompatibleNodeTypeFlowValidationDetailsDict(TypedDict):
    node: str
    incompatible_node_type: IncompatibleNodeTypeOrStr
    incompatible_node_name: str
