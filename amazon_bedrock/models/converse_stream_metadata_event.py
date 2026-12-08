from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_runtime_performance_configuration import (
    BedrockRuntimePerformanceConfiguration,
    BedrockRuntimePerformanceConfigurationDict,
)
from .converse_stream_metrics import ConverseStreamMetrics, ConverseStreamMetricsDict
from .converse_stream_trace import ConverseStreamTrace, ConverseStreamTraceDict
from .service_tier import ServiceTier, ServiceTierDict
from .token_usage import TokenUsage, TokenUsageDict


class ConverseStreamMetadataEvent(SdkBaseModel):
    usage: TokenUsage
    metrics: ConverseStreamMetrics
    trace: Optional[ConverseStreamTrace] = UNSET
    performance_config: Optional[BedrockRuntimePerformanceConfiguration] = Field(
        default=UNSET, alias="performanceConfig"
    )
    service_tier: Optional[ServiceTier] = Field(default=UNSET, alias="serviceTier")


class ConverseStreamMetadataEventDict(TypedDict):
    usage: TokenUsageDict
    metrics: ConverseStreamMetricsDict
    trace: NotRequired[ConverseStreamTraceDict]
    performance_config: NotRequired[BedrockRuntimePerformanceConfigurationDict]
    service_tier: NotRequired[ServiceTierDict]
