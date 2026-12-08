from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AgenticRetrieveBedrockRerankingModelConfiguration(SdkBaseModel):
    model_arn: str = Field(alias="modelArn")
    """The ARN of the Bedrock reranking model."""


class AgenticRetrieveBedrockRerankingModelConfigurationDict(TypedDict):
    model_arn: str
