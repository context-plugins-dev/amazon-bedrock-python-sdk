from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_foundation_model_context_enrichment_configuration import (
    BedrockFoundationModelContextEnrichmentConfiguration,
    BedrockFoundationModelContextEnrichmentConfigurationDict,
)


class ContextEnrichmentConfiguration(SdkBaseModel):
    type_: Literal["BEDROCK_FOUNDATION_MODEL"] = Field(default="BEDROCK_FOUNDATION_MODEL", alias="type")
    """The method used for context enrichment. It must be Amazon Bedrock foundation models."""

    bedrock_foundation_model_configuration: Optional[BedrockFoundationModelContextEnrichmentConfiguration] = Field(
        default=UNSET, alias="bedrockFoundationModelConfiguration"
    )


class ContextEnrichmentConfigurationDict(TypedDict):
    type_: Literal["BEDROCK_FOUNDATION_MODEL"]
    bedrock_foundation_model_configuration: NotRequired[BedrockFoundationModelContextEnrichmentConfigurationDict]
