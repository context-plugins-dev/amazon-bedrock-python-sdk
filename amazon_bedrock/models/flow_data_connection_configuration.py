from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FlowDataConnectionConfiguration(SdkBaseModel):
    source_output: str = Field(alias="sourceOutput")
    """The name of the output in the source node that the connection begins from."""

    target_input: str = Field(alias="targetInput")
    """The name of the input in the target node that the connection ends at."""


class FlowDataConnectionConfigurationDict(TypedDict):
    source_output: str
    target_input: str
