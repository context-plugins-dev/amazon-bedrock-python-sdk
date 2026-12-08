from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .bedrock_agent_runtime_metadata_attribute_schema import (
    BedrockAgentRuntimeMetadataAttributeSchema,
    BedrockAgentRuntimeMetadataAttributeSchemaDict,
)


class BedrockAgentRuntimeImplicitFilterConfiguration(SdkBaseModel):
    metadata_attributes: list[BedrockAgentRuntimeMetadataAttributeSchema] = Field(alias="metadataAttributes")
    """Metadata that can be used in a filter."""

    model_arn: str = Field(alias="modelArn")
    """The model that generates the filter."""


class BedrockAgentRuntimeImplicitFilterConfigurationDict(TypedDict):
    metadata_attributes: list[BedrockAgentRuntimeMetadataAttributeSchemaDict]
    model_arn: str
