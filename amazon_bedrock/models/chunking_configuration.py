from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.chunking_strategy import ChunkingStrategyOrStr
from .fixed_size_chunking_configuration import FixedSizeChunkingConfiguration, FixedSizeChunkingConfigurationDict
from .hierarchical_chunking_configuration import (
    HierarchicalChunkingConfiguration,
    HierarchicalChunkingConfigurationDict,
)
from .semantic_chunking_configuration import SemanticChunkingConfiguration, SemanticChunkingConfigurationDict


class ChunkingConfiguration(SdkBaseModel):
    chunking_strategy: ChunkingStrategyOrStr = Field(alias="chunkingStrategy")
    """Knowledge base can split your source data into chunks. A chunk refers to an excerpt from a data source that is
    returned when the knowledge base that it belongs to is queried. You have the following options for chunking your
    data. If you opt for NONE, then you may want to pre-process your files by splitting them up such that each file
    corresponds to a chunk. FIXED_SIZE – Amazon Bedrock splits your source data into chunks of the approximate size that
    you set in the fixedSizeChunkingConfiguration. HIERARCHICAL – Split documents into layers of chunks where the first
    layer contains large chunks, an"""

    fixed_size_chunking_configuration: Optional[FixedSizeChunkingConfiguration] = Field(
        default=UNSET, alias="fixedSizeChunkingConfiguration"
    )
    hierarchical_chunking_configuration: Optional[HierarchicalChunkingConfiguration] = Field(
        default=UNSET, alias="hierarchicalChunkingConfiguration"
    )
    semantic_chunking_configuration: Optional[SemanticChunkingConfiguration] = Field(
        default=UNSET, alias="semanticChunkingConfiguration"
    )


class ChunkingConfigurationDict(TypedDict):
    chunking_strategy: ChunkingStrategyOrStr
    fixed_size_chunking_configuration: NotRequired[FixedSizeChunkingConfigurationDict]
    hierarchical_chunking_configuration: NotRequired[HierarchicalChunkingConfigurationDict]
    semantic_chunking_configuration: NotRequired[SemanticChunkingConfigurationDict]
