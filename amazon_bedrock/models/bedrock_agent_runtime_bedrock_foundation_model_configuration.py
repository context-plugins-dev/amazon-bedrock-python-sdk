from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .bedrock_foundation_model_model_configuration import (
    BedrockFoundationModelModelConfiguration,
    BedrockFoundationModelModelConfigurationDict,
)


class BedrockAgentRuntimeBedrockFoundationModelConfiguration(SdkBaseModel):
    model_configuration: BedrockFoundationModelModelConfiguration = Field(alias="modelConfiguration")


class BedrockAgentRuntimeBedrockFoundationModelConfigurationDict(TypedDict):
    model_configuration: BedrockFoundationModelModelConfigurationDict
