from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FlowTraceNodeOutputNext(SdkBaseModel):
    node_name: str = Field(alias="nodeName")
    """The name of the next node that receives the output data."""

    input_field_name: str = Field(alias="inputFieldName")
    """The name of the input field in the next node that receives the data."""


class FlowTraceNodeOutputNextDict(TypedDict):
    node_name: str
    input_field_name: str
