from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_runtime_bedrock_foundation_model_configuration import (
    BedrockAgentRuntimeBedrockFoundationModelConfiguration,
    BedrockAgentRuntimeBedrockFoundationModelConfigurationDict,
)
from .enums.type_foundation_model_configuration import TypeFoundationModelConfigurationOrStr
from .mantle_foundation_model_configuration import (
    MantleFoundationModelConfiguration,
    MantleFoundationModelConfigurationDict,
)


class FoundationModelConfiguration(SdkBaseModel):
    type_: TypeFoundationModelConfigurationOrStr = Field(alias="type")
    """The type of foundation model configuration."""

    bedrock_foundation_model_configuration: Optional[BedrockAgentRuntimeBedrockFoundationModelConfiguration] = Field(
        default=UNSET, alias="bedrockFoundationModelConfiguration"
    )
    mantle_foundation_model_configuration: Optional[MantleFoundationModelConfiguration] = Field(
        default=UNSET, alias="mantleFoundationModelConfiguration"
    )


class FoundationModelConfigurationDict(TypedDict):
    type_: TypeFoundationModelConfigurationOrStr
    bedrock_foundation_model_configuration: NotRequired[BedrockAgentRuntimeBedrockFoundationModelConfigurationDict]
    mantle_foundation_model_configuration: NotRequired[MantleFoundationModelConfigurationDict]
