from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agentcore_control_vpc_config import BedrockAgentcoreControlVpcConfig, BedrockAgentcoreControlVpcConfigDict
from .enums.network_mode_amazon_bedrock_harnesses_api import NetworkModeAmazonBedrockHarnessesApiOrStr


class NetworkConfiguration(SdkBaseModel):
    network_mode: NetworkModeAmazonBedrockHarnessesApiOrStr = Field(alias="networkMode")
    """The network mode for the AgentCore Runtime."""

    network_mode_config: Optional[BedrockAgentcoreControlVpcConfig] = Field(default=UNSET, alias="networkModeConfig")


class NetworkConfigurationDict(TypedDict):
    network_mode: NetworkModeAmazonBedrockHarnessesApiOrStr
    network_mode_config: NotRequired[BedrockAgentcoreControlVpcConfigDict]
