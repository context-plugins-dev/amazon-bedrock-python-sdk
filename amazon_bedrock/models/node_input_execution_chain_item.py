from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_node_input_execution_chain_item import TypeNodeInputExecutionChainItemOrStr


class NodeInputExecutionChainItem(SdkBaseModel):
    node_name: str = Field(alias="nodeName")
    """The name of the node in the execution chain."""

    index: Optional[int] = UNSET
    """The index position of this item in the execution chain."""

    type_: TypeNodeInputExecutionChainItemOrStr = Field(alias="type")
    """The type of execution chain item. Supported values are Iterator and Loop."""


class NodeInputExecutionChainItemDict(TypedDict):
    node_name: str
    index: NotRequired[int]
    type_: TypeNodeInputExecutionChainItemOrStr
