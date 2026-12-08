from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agentic_retrieve_bedrock_reranking_configuration import (
    AgenticRetrieveBedrockRerankingConfiguration,
    AgenticRetrieveBedrockRerankingConfigurationDict,
)


class AgenticRetrieveRerankingConfiguration(SdkBaseModel):
    type_: Literal["BEDROCK_RERANKING_MODEL"] = Field(default="BEDROCK_RERANKING_MODEL", alias="type")
    """The type of reranking configuration."""

    bedrock_reranking_configuration: Optional[AgenticRetrieveBedrockRerankingConfiguration] = Field(
        default=UNSET, alias="bedrockRerankingConfiguration"
    )


class AgenticRetrieveRerankingConfigurationDict(TypedDict):
    type_: Literal["BEDROCK_RERANKING_MODEL"]
    bedrock_reranking_configuration: NotRequired[AgenticRetrieveBedrockRerankingConfigurationDict]
