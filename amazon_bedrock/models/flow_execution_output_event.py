from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .flow_output_field import FlowOutputField, FlowOutputFieldDict


class FlowExecutionOutputEvent(SdkBaseModel):
    node_name: str = Field(alias="nodeName")
    """The name of the node that produces the outputs."""

    timestamp: RFC3339DateTime
    """The timestamp when the outputs are produced."""

    fields: list[FlowOutputField]
    """A list of output fields produced by the flow."""


class FlowExecutionOutputEventDict(TypedDict):
    node_name: str
    timestamp: RFC3339DateTime
    fields: list[FlowOutputFieldDict]
