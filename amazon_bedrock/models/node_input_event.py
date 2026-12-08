from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .node_input_field import NodeInputField, NodeInputFieldDict


class NodeInputEvent(SdkBaseModel):
    node_name: str = Field(alias="nodeName")
    """The name of the node that received the inputs."""

    timestamp: RFC3339DateTime
    """The timestamp when the inputs were provided to the node."""

    fields: list[NodeInputField]
    """A list of input fields provided to the node."""


class NodeInputEventDict(TypedDict):
    node_name: str
    timestamp: RFC3339DateTime
    fields: list[NodeInputFieldDict]
