from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .metadata_configuration_for_reranking import (
    MetadataConfigurationForReranking,
    MetadataConfigurationForRerankingDict,
)
from .vector_search_bedrock_reranking_model_configuration import (
    VectorSearchBedrockRerankingModelConfiguration,
    VectorSearchBedrockRerankingModelConfigurationDict,
)


class VectorSearchBedrockRerankingConfiguration(SdkBaseModel):
    model_configuration: VectorSearchBedrockRerankingModelConfiguration = Field(alias="modelConfiguration")
    number_of_reranked_results: Optional[int] = Field(default=UNSET, alias="numberOfRerankedResults")
    """The maximum number of results to rerank. This limits how many of the initial vector search results will be
    processed by the reranking model. A smaller number improves performance but may exclude potentially relevant
    results."""

    metadata_configuration: Optional[MetadataConfigurationForReranking] = Field(
        default=UNSET, alias="metadataConfiguration"
    )


class VectorSearchBedrockRerankingConfigurationDict(TypedDict):
    model_configuration: VectorSearchBedrockRerankingModelConfigurationDict
    number_of_reranked_results: NotRequired[int]
    metadata_configuration: NotRequired[MetadataConfigurationForRerankingDict]
