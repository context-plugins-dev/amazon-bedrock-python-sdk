from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_node_output_field import TypeNodeOutputFieldOrStr
from .node_execution_content import NodeExecutionContent, NodeExecutionContentDict
from .node_output_next import NodeOutputNext, NodeOutputNextDict


class NodeOutputField(SdkBaseModel):
    name: str
    """The name of the output field as defined in the node's output schema."""

    content: NodeExecutionContent
    """Exactly one member is set."""

    next: Optional[list[NodeOutputNext]] = UNSET
    """The next node that receives output data from this field."""

    type_: Optional[TypeNodeOutputFieldOrStr] = Field(default=UNSET, alias="type")
    """The data type of the output field for compatibility validation."""


class NodeOutputFieldDict(TypedDict):
    name: str
    content: NodeExecutionContentDict
    next: NotRequired[list[NodeOutputNextDict]]
    type_: NotRequired[TypeNodeOutputFieldOrStr]
