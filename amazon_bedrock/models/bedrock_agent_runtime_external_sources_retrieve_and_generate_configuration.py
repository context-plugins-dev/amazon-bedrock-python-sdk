from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_runtime_external_sources_generation_configuration import (
    BedrockAgentRuntimeExternalSourcesGenerationConfiguration,
    BedrockAgentRuntimeExternalSourcesGenerationConfigurationDict,
)
from .external_source import ExternalSource, ExternalSourceDict


class BedrockAgentRuntimeExternalSourcesRetrieveAndGenerateConfiguration(SdkBaseModel):
    model_arn: str = Field(alias="modelArn")
    """The model Amazon Resource Name (ARN) for the external source wrapper object in the retrieveAndGenerate
    function."""

    sources: list[ExternalSource]
    """The document for the external source wrapper object in the retrieveAndGenerate function."""

    generation_configuration: Optional[BedrockAgentRuntimeExternalSourcesGenerationConfiguration] = Field(
        default=UNSET, alias="generationConfiguration"
    )


class BedrockAgentRuntimeExternalSourcesRetrieveAndGenerateConfigurationDict(TypedDict):
    model_arn: str
    sources: list[ExternalSourceDict]
    generation_configuration: NotRequired[BedrockAgentRuntimeExternalSourcesGenerationConfigurationDict]
