from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class HierarchicalChunkingLevelConfiguration(SdkBaseModel):
    max_tokens: int = Field(alias="maxTokens")
    """The maximum number of tokens that a chunk can contain in this layer."""


class HierarchicalChunkingLevelConfigurationDict(TypedDict):
    max_tokens: int
