from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agentcore_control_vpc_config import BedrockAgentcoreControlVpcConfig, BedrockAgentcoreControlVpcConfigDict
from .enums.network_mode import NetworkModeOrStr


class BrowserNetworkConfiguration(SdkBaseModel):
    network_mode: NetworkModeOrStr = Field(alias="networkMode")
    """The network mode for the browser. This field specifies how the browser connects to the network."""

    vpc_config: Optional[BedrockAgentcoreControlVpcConfig] = Field(default=UNSET, alias="vpcConfig")


class BrowserNetworkConfigurationDict(TypedDict):
    network_mode: NetworkModeOrStr
    vpc_config: NotRequired[BedrockAgentcoreControlVpcConfigDict]
