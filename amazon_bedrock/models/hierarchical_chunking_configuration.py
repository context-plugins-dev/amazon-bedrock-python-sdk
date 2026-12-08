from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .hierarchical_chunking_level_configuration import (
    HierarchicalChunkingLevelConfiguration,
    HierarchicalChunkingLevelConfigurationDict,
)


class HierarchicalChunkingConfiguration(SdkBaseModel):
    level_configurations: list[HierarchicalChunkingLevelConfiguration] = Field(alias="levelConfigurations")
    """Token settings for each layer."""

    overlap_tokens: int = Field(alias="overlapTokens")
    """The number of tokens to repeat across chunks in the same layer."""


class HierarchicalChunkingConfigurationDict(TypedDict):
    level_configurations: list[HierarchicalChunkingLevelConfigurationDict]
    overlap_tokens: int
