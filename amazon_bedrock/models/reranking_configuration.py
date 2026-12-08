from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .bedrock_reranking_configuration import BedrockRerankingConfiguration, BedrockRerankingConfigurationDict


class RerankingConfiguration(SdkBaseModel):
    type_: Literal["BEDROCK_RERANKING_MODEL"] = Field(default="BEDROCK_RERANKING_MODEL", alias="type")
    """The type of reranker that the configurations apply to."""

    bedrock_reranking_configuration: BedrockRerankingConfiguration = Field(alias="bedrockRerankingConfiguration")


class RerankingConfigurationDict(TypedDict):
    type_: Literal["BEDROCK_RERANKING_MODEL"]
    bedrock_reranking_configuration: BedrockRerankingConfigurationDict
