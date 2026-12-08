from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_vector_search_bedrock_reranking_configuration import (
    BedrockAgentVectorSearchBedrockRerankingConfiguration,
    BedrockAgentVectorSearchBedrockRerankingConfigurationDict,
)


class BedrockAgentVectorSearchRerankingConfiguration(SdkBaseModel):
    type_: Literal["BEDROCK_RERANKING_MODEL"] = Field(default="BEDROCK_RERANKING_MODEL", alias="type")
    """Specifies the type of reranking model to use. Currently, the only supported value is BEDROCK_RERANKING_MODEL."""

    bedrock_reranking_configuration: Optional[BedrockAgentVectorSearchBedrockRerankingConfiguration] = Field(
        default=UNSET, alias="bedrockRerankingConfiguration"
    )


class BedrockAgentVectorSearchRerankingConfigurationDict(TypedDict):
    type_: Literal["BEDROCK_RERANKING_MODEL"]
    bedrock_reranking_configuration: NotRequired[BedrockAgentVectorSearchBedrockRerankingConfigurationDict]
