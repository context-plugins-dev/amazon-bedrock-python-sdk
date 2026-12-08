from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_reranking_model_configuration import (
    BedrockRerankingModelConfiguration,
    BedrockRerankingModelConfigurationDict,
)


class BedrockRerankingConfiguration(SdkBaseModel):
    number_of_results: Optional[int] = Field(default=UNSET, alias="numberOfResults")
    """The number of results to return after reranking."""

    model_configuration: BedrockRerankingModelConfiguration = Field(alias="modelConfiguration")


class BedrockRerankingConfigurationDict(TypedDict):
    number_of_results: NotRequired[int]
    model_configuration: BedrockRerankingModelConfigurationDict
