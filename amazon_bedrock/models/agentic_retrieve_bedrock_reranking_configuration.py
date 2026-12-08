from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .agentic_retrieve_bedrock_reranking_model_configuration import (
    AgenticRetrieveBedrockRerankingModelConfiguration,
    AgenticRetrieveBedrockRerankingModelConfigurationDict,
)


class AgenticRetrieveBedrockRerankingConfiguration(SdkBaseModel):
    model_configuration: AgenticRetrieveBedrockRerankingModelConfiguration = Field(alias="modelConfiguration")


class AgenticRetrieveBedrockRerankingConfigurationDict(TypedDict):
    model_configuration: AgenticRetrieveBedrockRerankingModelConfigurationDict
