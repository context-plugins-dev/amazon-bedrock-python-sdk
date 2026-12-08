from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vector_search_bedrock_reranking_configuration import (
    VectorSearchBedrockRerankingConfiguration,
    VectorSearchBedrockRerankingConfigurationDict,
)


class VectorSearchRerankingConfiguration(SdkBaseModel):
    type_: Literal["BEDROCK_RERANKING_MODEL"] = Field(default="BEDROCK_RERANKING_MODEL", alias="type")
    """The type of reranking to apply to vector search results. Currently, the only supported value is BEDROCK, which
    uses Amazon Bedrock foundation models for reranking."""

    bedrock_reranking_configuration: Optional[VectorSearchBedrockRerankingConfiguration] = Field(
        default=UNSET, alias="bedrockRerankingConfiguration"
    )


class VectorSearchRerankingConfigurationDict(TypedDict):
    type_: Literal["BEDROCK_RERANKING_MODEL"]
    bedrock_reranking_configuration: NotRequired[VectorSearchBedrockRerankingConfigurationDict]
