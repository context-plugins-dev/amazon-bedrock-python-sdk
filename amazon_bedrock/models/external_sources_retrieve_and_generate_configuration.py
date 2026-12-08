from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .external_source import ExternalSource, ExternalSourceDict
from .external_sources_generation_configuration import (
    ExternalSourcesGenerationConfiguration,
    ExternalSourcesGenerationConfigurationDict,
)


class ExternalSourcesRetrieveAndGenerateConfiguration(SdkBaseModel):
    model_arn: str = Field(alias="modelArn")
    """The Amazon Resource Name (ARN) of the foundation model or inference profile used to generate responses."""

    sources: list[ExternalSource]
    """The document for the external source wrapper object in the retrieveAndGenerate function."""

    generation_configuration: Optional[ExternalSourcesGenerationConfiguration] = Field(
        default=UNSET, alias="generationConfiguration"
    )


class ExternalSourcesRetrieveAndGenerateConfigurationDict(TypedDict):
    model_arn: str
    sources: list[ExternalSourceDict]
    generation_configuration: NotRequired[ExternalSourcesGenerationConfigurationDict]
