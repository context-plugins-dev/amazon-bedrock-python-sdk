from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ManagedSearchBedrockRerankingModelConfiguration(SdkBaseModel):
    model_arn: str = Field(alias="modelArn")
    """The ARN of the Bedrock reranking model."""

    additional_model_request_fields: Optional[dict[str, dict[str, Any]]] = Field(
        default=UNSET, alias="additionalModelRequestFields"
    )
    """Additional request fields to pass to the reranking model."""


class ManagedSearchBedrockRerankingModelConfigurationDict(TypedDict):
    model_arn: str
    additional_model_request_fields: NotRequired[dict[str, dict[str, Any]]]
