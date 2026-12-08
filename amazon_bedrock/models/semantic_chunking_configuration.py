from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SemanticChunkingConfiguration(SdkBaseModel):
    max_tokens: int = Field(alias="maxTokens")
    """The maximum number of tokens that a chunk can contain."""

    buffer_size: int = Field(alias="bufferSize")
    """The buffer size."""

    breakpoint_percentile_threshold: int = Field(alias="breakpointPercentileThreshold")
    """The dissimilarity threshold for splitting chunks."""


class SemanticChunkingConfigurationDict(TypedDict):
    max_tokens: int
    buffer_size: int
    breakpoint_percentile_threshold: int
