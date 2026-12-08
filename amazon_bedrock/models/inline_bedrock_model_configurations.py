from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_runtime_performance_configuration import (
    BedrockAgentRuntimePerformanceConfiguration,
    BedrockAgentRuntimePerformanceConfigurationDict,
)


class InlineBedrockModelConfigurations(SdkBaseModel):
    performance_config: Optional[BedrockAgentRuntimePerformanceConfiguration] = Field(
        default=UNSET, alias="performanceConfig"
    )


class InlineBedrockModelConfigurationsDict(TypedDict):
    performance_config: NotRequired[BedrockAgentRuntimePerformanceConfigurationDict]
