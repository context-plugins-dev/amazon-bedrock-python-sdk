from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VectorSearchBedrockRerankingModelConfiguration(SdkBaseModel):
    model_arn: str = Field(alias="modelArn")
    """The Amazon Resource Name (ARN) of the foundation model to use for reranking. This model processes the query and
    search results to determine a more relevant ordering."""

    additional_model_request_fields: Optional[dict[str, dict[str, Any]]] = Field(
        default=UNSET, alias="additionalModelRequestFields"
    )
    """A list of additional fields to include in the model request during reranking. These fields provide extra context
    or configuration options specific to the selected foundation model."""


class VectorSearchBedrockRerankingModelConfigurationDict(TypedDict):
    model_arn: str
    additional_model_request_fields: NotRequired[dict[str, dict[str, Any]]]
