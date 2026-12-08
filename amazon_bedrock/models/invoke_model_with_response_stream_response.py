from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.performance_config_latency import PerformanceConfigLatencyOrStr
from .enums.service_tier_amazon_bedrock_inference_api import ServiceTierAmazonBedrockInferenceApiOrStr
from .response_stream import ResponseStream, ResponseStreamDict


class InvokeModelWithResponseStreamResponse(SdkBaseModel):
    body: ResponseStream
    """Exactly one member is set."""

    content_type: str = Field(alias="contentType")
    """The MIME type of the inference result."""

    performance_config_latency: Optional[PerformanceConfigLatencyOrStr] = Field(
        default=UNSET, alias="performanceConfigLatency"
    )
    """Model performance settings for the request."""

    service_tier: Optional[ServiceTierAmazonBedrockInferenceApiOrStr] = Field(default=UNSET, alias="serviceTier")
    """Specifies the processing tier type used for serving the request."""


class InvokeModelWithResponseStreamResponseDict(TypedDict):
    body: ResponseStreamDict
    content_type: str
    performance_config_latency: NotRequired[PerformanceConfigLatencyOrStr]
    service_tier: NotRequired[ServiceTierAmazonBedrockInferenceApiOrStr]
