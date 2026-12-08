from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enrichment_strategy_configuration import EnrichmentStrategyConfiguration, EnrichmentStrategyConfigurationDict


class BedrockFoundationModelContextEnrichmentConfiguration(SdkBaseModel):
    enrichment_strategy_configuration: EnrichmentStrategyConfiguration = Field(alias="enrichmentStrategyConfiguration")
    model_arn: str = Field(alias="modelArn")
    """The Amazon Resource Name (ARN) of the model used to create vector embeddings for the knowledge base."""


class BedrockFoundationModelContextEnrichmentConfigurationDict(TypedDict):
    enrichment_strategy_configuration: EnrichmentStrategyConfigurationDict
    model_arn: str
