from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .chunking_configuration import ChunkingConfiguration, ChunkingConfigurationDict
from .context_enrichment_configuration import ContextEnrichmentConfiguration, ContextEnrichmentConfigurationDict
from .custom_transformation_configuration import (
    CustomTransformationConfiguration,
    CustomTransformationConfigurationDict,
)
from .parsing_configuration import ParsingConfiguration, ParsingConfigurationDict


class VectorIngestionConfiguration(SdkBaseModel):
    chunking_configuration: Optional[ChunkingConfiguration] = Field(default=UNSET, alias="chunkingConfiguration")
    custom_transformation_configuration: Optional[CustomTransformationConfiguration] = Field(
        default=UNSET, alias="customTransformationConfiguration"
    )
    parsing_configuration: Optional[ParsingConfiguration] = Field(default=UNSET, alias="parsingConfiguration")
    context_enrichment_configuration: Optional[ContextEnrichmentConfiguration] = Field(
        default=UNSET, alias="contextEnrichmentConfiguration"
    )


class VectorIngestionConfigurationDict(TypedDict):
    chunking_configuration: NotRequired[ChunkingConfigurationDict]
    custom_transformation_configuration: NotRequired[CustomTransformationConfigurationDict]
    parsing_configuration: NotRequired[ParsingConfigurationDict]
    context_enrichment_configuration: NotRequired[ContextEnrichmentConfigurationDict]
