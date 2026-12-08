from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .flow_execution_content import FlowExecutionContent, FlowExecutionContentDict


class FlowInputField(SdkBaseModel):
    name: str
    """The name of the input field as defined in the flow's input schema."""

    content: FlowExecutionContent
    """Exactly one member is set."""


class FlowInputFieldDict(TypedDict):
    name: str
    content: FlowExecutionContentDict
