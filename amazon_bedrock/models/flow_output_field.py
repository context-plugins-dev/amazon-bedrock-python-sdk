from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .flow_execution_content import FlowExecutionContent, FlowExecutionContentDict


class FlowOutputField(SdkBaseModel):
    name: str
    """The name of the output field as defined in the flow's output schema."""

    content: FlowExecutionContent
    """Exactly one member is set."""


class FlowOutputFieldDict(TypedDict):
    name: str
    content: FlowExecutionContentDict
