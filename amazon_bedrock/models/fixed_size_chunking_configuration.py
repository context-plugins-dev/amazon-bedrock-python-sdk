from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FixedSizeChunkingConfiguration(SdkBaseModel):
    max_tokens: int = Field(alias="maxTokens")
    """The maximum number of tokens to include in a chunk."""

    overlap_percentage: int = Field(alias="overlapPercentage")
    """The percentage of overlap between adjacent chunks of a data source."""


class FixedSizeChunkingConfigurationDict(TypedDict):
    max_tokens: int
    overlap_percentage: int
