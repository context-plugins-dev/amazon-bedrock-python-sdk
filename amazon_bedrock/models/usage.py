from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Usage(SdkBaseModel):
    input_tokens: Optional[int] = Field(default=UNSET, alias="inputTokens")
    """Contains information about the input tokens from the foundation model usage."""

    output_tokens: Optional[int] = Field(default=UNSET, alias="outputTokens")
    """Contains information about the output tokens from the foundation model usage."""


class UsageDict(TypedDict):
    input_tokens: NotRequired[int]
    output_tokens: NotRequired[int]
