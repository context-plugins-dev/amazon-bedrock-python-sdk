from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_runtime_performance_configuration import (
    BedrockRuntimePerformanceConfiguration,
    BedrockRuntimePerformanceConfigurationDict,
)
from .converse_metrics import ConverseMetrics, ConverseMetricsDict
from .converse_output import ConverseOutput, ConverseOutputDict
from .converse_trace import ConverseTrace, ConverseTraceDict
from .enums.stop_reason import StopReasonOrStr
from .service_tier import ServiceTier, ServiceTierDict
from .token_usage import TokenUsage, TokenUsageDict


class ConverseResponse(SdkBaseModel):
    output: ConverseOutput
    """Exactly one member is set."""

    stop_reason: StopReasonOrStr = Field(alias="stopReason")
    """The reason why the model stopped generating output."""

    usage: TokenUsage
    metrics: ConverseMetrics
    additional_model_response_fields: Optional[dict[str, Any]] = Field(
        default=UNSET, alias="additionalModelResponseFields"
    )
    """Additional fields in the response that are unique to the model."""

    trace: Optional[ConverseTrace] = UNSET
    performance_config: Optional[BedrockRuntimePerformanceConfiguration] = Field(
        default=UNSET, alias="performanceConfig"
    )
    service_tier: Optional[ServiceTier] = Field(default=UNSET, alias="serviceTier")


class ConverseResponseDict(TypedDict):
    output: ConverseOutputDict
    stop_reason: StopReasonOrStr
    usage: TokenUsageDict
    metrics: ConverseMetricsDict
    additional_model_response_fields: NotRequired[dict[str, Any]]
    trace: NotRequired[ConverseTraceDict]
    performance_config: NotRequired[BedrockRuntimePerformanceConfigurationDict]
    service_tier: NotRequired[ServiceTierDict]
