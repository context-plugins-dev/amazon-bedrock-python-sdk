from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .node_output_field import NodeOutputField, NodeOutputFieldDict


class NodeOutputEvent(SdkBaseModel):
    node_name: str = Field(alias="nodeName")
    """The name of the node that produced the outputs."""

    timestamp: RFC3339DateTime
    """The timestamp when the outputs were produced by the node."""

    fields: list[NodeOutputField]
    """A list of output fields produced by the node."""


class NodeOutputEventDict(TypedDict):
    node_name: str
    timestamp: RFC3339DateTime
    fields: list[NodeOutputFieldDict]
