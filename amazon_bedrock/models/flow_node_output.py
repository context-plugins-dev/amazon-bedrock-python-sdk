from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_flow_node_output import TypeFlowNodeOutputOrStr


class FlowNodeOutput(SdkBaseModel):
    name: str
    """A name for the output that you can reference."""

    type_: TypeFlowNodeOutputOrStr = Field(alias="type")
    """The data type of the output. If the output doesn't match this type at runtime, a validation error will be
    thrown."""


class FlowNodeOutputDict(TypedDict):
    name: str
    type_: TypeFlowNodeOutputOrStr
