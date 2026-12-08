from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.latency_amazon_bedrock_evaluation_jobs_api import LatencyAmazonBedrockEvaluationJobsApiOrStr


class PerformanceConfiguration(SdkBaseModel):
    latency: Optional[LatencyAmazonBedrockEvaluationJobsApiOrStr] = UNSET
    """Specifies whether to use the latency-optimized or standard version of a model or inference profile."""


class PerformanceConfigurationDict(TypedDict):
    latency: NotRequired[LatencyAmazonBedrockEvaluationJobsApiOrStr]
