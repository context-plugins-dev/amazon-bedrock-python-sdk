from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_bedrock_agent_runtime_metadata_attribute_schema import (
    TypeBedrockAgentRuntimeMetadataAttributeSchemaOrStr,
)


class BedrockAgentRuntimeMetadataAttributeSchema(SdkBaseModel):
    key: str
    """The attribute's key."""

    type_: TypeBedrockAgentRuntimeMetadataAttributeSchemaOrStr = Field(alias="type")
    """The attribute's type."""

    description: str
    """The attribute's description."""


class BedrockAgentRuntimeMetadataAttributeSchemaDict(TypedDict):
    key: str
    type_: TypeBedrockAgentRuntimeMetadataAttributeSchemaOrStr
    description: str
