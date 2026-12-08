from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HarnessTokenUsage(SdkBaseModel):
    input_tokens: int = Field(alias="inputTokens")
    """The number of input tokens consumed."""

    output_tokens: int = Field(alias="outputTokens")
    """The number of output tokens generated."""

    total_tokens: int = Field(alias="totalTokens")
    """The total number of tokens consumed."""

    cache_read_input_tokens: Optional[int] = Field(default=UNSET, alias="cacheReadInputTokens")
    """The number of input tokens read from cache."""

    cache_write_input_tokens: Optional[int] = Field(default=UNSET, alias="cacheWriteInputTokens")
    """The number of input tokens written to cache."""


class HarnessTokenUsageDict(TypedDict):
    input_tokens: int
    output_tokens: int
    total_tokens: int
    cache_read_input_tokens: NotRequired[int]
    cache_write_input_tokens: NotRequired[int]
