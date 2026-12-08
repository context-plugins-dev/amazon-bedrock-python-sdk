from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_runtime_vector_search_bedrock_reranking_configuration import (
    BedrockAgentRuntimeVectorSearchBedrockRerankingConfiguration,
    BedrockAgentRuntimeVectorSearchBedrockRerankingConfigurationDict,
)


class BedrockAgentRuntimeVectorSearchRerankingConfiguration(SdkBaseModel):
    type_: Literal["BEDROCK_RERANKING_MODEL"] = Field(default="BEDROCK_RERANKING_MODEL", alias="type")
    """The type of reranker model."""

    bedrock_reranking_configuration: Optional[BedrockAgentRuntimeVectorSearchBedrockRerankingConfiguration] = Field(
        default=UNSET, alias="bedrockRerankingConfiguration"
    )


class BedrockAgentRuntimeVectorSearchRerankingConfigurationDict(TypedDict):
    type_: Literal["BEDROCK_RERANKING_MODEL"]
    bedrock_reranking_configuration: NotRequired[BedrockAgentRuntimeVectorSearchBedrockRerankingConfigurationDict]
