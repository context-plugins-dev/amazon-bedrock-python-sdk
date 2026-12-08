from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_runtime_metadata_configuration_for_reranking import (
    BedrockAgentRuntimeMetadataConfigurationForReranking,
    BedrockAgentRuntimeMetadataConfigurationForRerankingDict,
)
from .bedrock_agent_runtime_vector_search_bedrock_reranking_model_configuration import (
    BedrockAgentRuntimeVectorSearchBedrockRerankingModelConfiguration,
    BedrockAgentRuntimeVectorSearchBedrockRerankingModelConfigurationDict,
)


class BedrockAgentRuntimeVectorSearchBedrockRerankingConfiguration(SdkBaseModel):
    model_configuration: BedrockAgentRuntimeVectorSearchBedrockRerankingModelConfiguration = Field(
        alias="modelConfiguration"
    )
    number_of_reranked_results: Optional[int] = Field(default=UNSET, alias="numberOfRerankedResults")
    """The number of results to return after reranking."""

    metadata_configuration: Optional[BedrockAgentRuntimeMetadataConfigurationForReranking] = Field(
        default=UNSET, alias="metadataConfiguration"
    )


class BedrockAgentRuntimeVectorSearchBedrockRerankingConfigurationDict(TypedDict):
    model_configuration: BedrockAgentRuntimeVectorSearchBedrockRerankingModelConfigurationDict
    number_of_reranked_results: NotRequired[int]
    metadata_configuration: NotRequired[BedrockAgentRuntimeMetadataConfigurationForRerankingDict]
