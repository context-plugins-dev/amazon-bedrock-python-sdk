from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agentcore_control_vpc_config import BedrockAgentcoreControlVpcConfig, BedrockAgentcoreControlVpcConfigDict
from .enums.network_mode_amazon_bedrock_code_interpreters_api import NetworkModeAmazonBedrockCodeInterpretersApiOrStr


class CodeInterpreterNetworkConfiguration(SdkBaseModel):
    network_mode: NetworkModeAmazonBedrockCodeInterpretersApiOrStr = Field(alias="networkMode")
    """The network mode for the code interpreter. This field specifies how the code interpreter connects to the
    network."""

    vpc_config: Optional[BedrockAgentcoreControlVpcConfig] = Field(default=UNSET, alias="vpcConfig")


class CodeInterpreterNetworkConfigurationDict(TypedDict):
    network_mode: NetworkModeAmazonBedrockCodeInterpretersApiOrStr
    vpc_config: NotRequired[BedrockAgentcoreControlVpcConfigDict]
