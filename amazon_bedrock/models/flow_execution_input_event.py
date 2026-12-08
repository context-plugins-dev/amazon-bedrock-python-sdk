from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .flow_input_field import FlowInputField, FlowInputFieldDict


class FlowExecutionInputEvent(SdkBaseModel):
    node_name: str = Field(alias="nodeName")
    """The name of the node that receives the inputs."""

    timestamp: RFC3339DateTime
    """The timestamp when the inputs are provided."""

    fields: list[FlowInputField]
    """A list of input fields provided to the flow."""


class FlowExecutionInputEventDict(TypedDict):
    node_name: str
    timestamp: RFC3339DateTime
    fields: list[FlowInputFieldDict]
