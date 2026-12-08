from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ChunkingStrategy(str, Enum):
    """Knowledge base can split your source data into chunks. A chunk refers to an excerpt from a data source that is
    returned when the knowledge base that it belongs to is queried. You have the following options for chunking your
    data. If you opt for NONE, then you may want to pre-process your files by splitting them up such that each file
    corresponds to a chunk. FIXED_SIZE – Amazon Bedrock splits your source data into chunks of the approximate size that
    you set in the fixedSizeChunkingConfiguration. HIERARCHICAL – Split documents into layers of chunks where the first
    layer contains large chunks, an"""

    FIXED_SIZE = "FIXED_SIZE"
    NONE = "NONE"
    HIERARCHICAL = "HIERARCHICAL"
    SEMANTIC = "SEMANTIC"

    __str__ = str.__str__


ChunkingStrategyOrStr: TypeAlias = Annotated[ChunkingStrategy | str, open_enum_validator(ChunkingStrategy)]
