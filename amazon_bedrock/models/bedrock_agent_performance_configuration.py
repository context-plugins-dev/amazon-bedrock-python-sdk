from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.latency_amazon_bedrock_flows_api import LatencyAmazonBedrockFlowsApiOrStr


class BedrockAgentPerformanceConfiguration(SdkBaseModel):
    latency: Optional[LatencyAmazonBedrockFlowsApiOrStr] = UNSET
    """The latency optimization setting."""


class BedrockAgentPerformanceConfigurationDict(TypedDict):
    latency: NotRequired[LatencyAmazonBedrockFlowsApiOrStr]
