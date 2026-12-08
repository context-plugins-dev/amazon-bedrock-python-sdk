from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BedrockAgentVectorSearchBedrockRerankingModelConfiguration(SdkBaseModel):
    model_arn: str = Field(alias="modelArn")
    """The Amazon Resource Name (ARN) of the Amazon Bedrock reranker model."""

    additional_model_request_fields: Optional[dict[str, dict[str, Any]]] = Field(
        default=UNSET, alias="additionalModelRequestFields"
    )
    """Specifies additional model-specific request parameters as key-value pairs that are included in the request to the
    Amazon Bedrock reranker model."""


class BedrockAgentVectorSearchBedrockRerankingModelConfigurationDict(TypedDict):
    model_arn: str
    additional_model_request_fields: NotRequired[dict[str, dict[str, Any]]]
