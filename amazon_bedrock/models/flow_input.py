from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .flow_input_content import FlowInputContent, FlowInputContentDict


class FlowInput(SdkBaseModel):
    node_name: str = Field(alias="nodeName")
    """The name of the flow input node that begins the prompt flow."""

    node_output_name: Optional[str] = Field(default=UNSET, alias="nodeOutputName")
    """The name of the output from the flow input node that begins the prompt flow."""

    content: FlowInputContent
    """Exactly one member is set."""

    node_input_name: Optional[str] = Field(default=UNSET, alias="nodeInputName")
    """The name of the input from the flow input node."""


class FlowInputDict(TypedDict):
    node_name: str
    node_output_name: NotRequired[str]
    content: FlowInputContentDict
    node_input_name: NotRequired[str]
