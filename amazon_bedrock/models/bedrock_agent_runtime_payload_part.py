from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribution import Attribution, AttributionDict


class BedrockAgentRuntimePayloadPart(SdkBaseModel):
    bytes_: Optional[str] = Field(default=UNSET, alias="bytes")
    """A part of the agent response in bytes."""

    attribution: Optional[Attribution] = UNSET


class BedrockAgentRuntimePayloadPartDict(TypedDict):
    bytes_: NotRequired[str]
    attribution: NotRequired[AttributionDict]
