from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_metadata_configuration_for_reranking import (
    BedrockAgentMetadataConfigurationForReranking,
    BedrockAgentMetadataConfigurationForRerankingDict,
)
from .bedrock_agent_vector_search_bedrock_reranking_model_configuration import (
    BedrockAgentVectorSearchBedrockRerankingModelConfiguration,
    BedrockAgentVectorSearchBedrockRerankingModelConfigurationDict,
)


class BedrockAgentVectorSearchBedrockRerankingConfiguration(SdkBaseModel):
    model_configuration: BedrockAgentVectorSearchBedrockRerankingModelConfiguration = Field(alias="modelConfiguration")
    number_of_reranked_results: Optional[int] = Field(default=UNSET, alias="numberOfRerankedResults")
    """Specifies the number of results to return after reranking."""

    metadata_configuration: Optional[BedrockAgentMetadataConfigurationForReranking] = Field(
        default=UNSET, alias="metadataConfiguration"
    )


class BedrockAgentVectorSearchBedrockRerankingConfigurationDict(TypedDict):
    model_configuration: BedrockAgentVectorSearchBedrockRerankingModelConfigurationDict
    number_of_reranked_results: NotRequired[int]
    metadata_configuration: NotRequired[BedrockAgentMetadataConfigurationForRerankingDict]
