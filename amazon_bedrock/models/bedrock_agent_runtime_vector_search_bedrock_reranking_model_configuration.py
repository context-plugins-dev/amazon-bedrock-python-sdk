from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BedrockAgentRuntimeVectorSearchBedrockRerankingModelConfiguration(SdkBaseModel):
    model_arn: str = Field(alias="modelArn")
    """The ARN of the reranker model to use."""

    additional_model_request_fields: Optional[dict[str, dict[str, Any]]] = Field(
        default=UNSET, alias="additionalModelRequestFields"
    )
    """A JSON object whose keys are request fields for the model and whose values are values for those fields."""


class BedrockAgentRuntimeVectorSearchBedrockRerankingModelConfigurationDict(TypedDict):
    model_arn: str
    additional_model_request_fields: NotRequired[dict[str, dict[str, Any]]]
