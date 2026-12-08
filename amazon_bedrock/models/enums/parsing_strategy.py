from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ParsingStrategy(str, Enum):
    """The parsing strategy for the data source. For managed knowledge bases, the strategy that you can select depends
    on the embedding model that your knowledge base uses: If your knowledge base uses a native multimodal embedding
    model, specify MULTI_MODAL_EMBEDDINGS. With this strategy, files are sent directly to the embedding model instead of
    being parsed into text. This is the only strategy that is supported for these knowledge bases. Otherwise, specify
    SMART_PARSING. For more information, see Customize ingestion for managed knowledge bases."""

    BEDROCK_FOUNDATION_MODEL = "BEDROCK_FOUNDATION_MODEL"
    BEDROCK_DATA_AUTOMATION = "BEDROCK_DATA_AUTOMATION"
    SMART_PARSING = "SMART_PARSING"
    MULTI_MODAL_EMBEDDINGS = "MULTI_MODAL_EMBEDDINGS"

    __str__ = str.__str__


ParsingStrategyOrStr: TypeAlias = Annotated[ParsingStrategy | str, open_enum_validator(ParsingStrategy)]
