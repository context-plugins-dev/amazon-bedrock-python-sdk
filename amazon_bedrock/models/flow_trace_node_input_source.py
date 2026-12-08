from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FlowTraceNodeInputSource(SdkBaseModel):
    node_name: str = Field(alias="nodeName")
    """The name of the source node that provides the input data."""

    output_field_name: str = Field(alias="outputFieldName")
    """The name of the output field from the source node."""

    expression: str
    """The expression used to extract data from the source."""


class FlowTraceNodeInputSourceDict(TypedDict):
    node_name: str
    output_field_name: str
    expression: str
