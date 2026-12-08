from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.category import CategoryOrStr
from .enums.type_node_input_field import TypeNodeInputFieldOrStr
from .node_execution_content import NodeExecutionContent, NodeExecutionContentDict
from .node_input_execution_chain_item import NodeInputExecutionChainItem, NodeInputExecutionChainItemDict
from .node_input_source import NodeInputSource, NodeInputSourceDict


class NodeInputField(SdkBaseModel):
    name: str
    """The name of the input field as defined in the node's input schema."""

    content: NodeExecutionContent
    """Exactly one member is set."""

    source: Optional[NodeInputSource] = UNSET
    type_: Optional[TypeNodeInputFieldOrStr] = Field(default=UNSET, alias="type")
    """The data type of the input field for compatibility validation."""

    category: Optional[CategoryOrStr] = UNSET
    """The category of the input field."""

    execution_chain: Optional[list[NodeInputExecutionChainItem]] = Field(default=UNSET, alias="executionChain")
    """The execution path through nested nodes like iterators and loops."""


class NodeInputFieldDict(TypedDict):
    name: str
    content: NodeExecutionContentDict
    source: NotRequired[NodeInputSourceDict]
    type_: NotRequired[TypeNodeInputFieldOrStr]
    category: NotRequired[CategoryOrStr]
    execution_chain: NotRequired[list[NodeInputExecutionChainItemDict]]
