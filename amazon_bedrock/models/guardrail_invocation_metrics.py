from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .guardrail_coverage import GuardrailCoverage, GuardrailCoverageDict
from .guardrail_usage import GuardrailUsage, GuardrailUsageDict


class GuardrailInvocationMetrics(SdkBaseModel):
    guardrail_processing_latency: Optional[int] = Field(default=UNSET, alias="guardrailProcessingLatency")
    """The processing latency details for the guardrail invocation metrics."""

    usage: Optional[GuardrailUsage] = UNSET
    guardrail_coverage: Optional[GuardrailCoverage] = Field(default=UNSET, alias="guardrailCoverage")


class GuardrailInvocationMetricsDict(TypedDict):
    guardrail_processing_latency: NotRequired[int]
    usage: NotRequired[GuardrailUsageDict]
    guardrail_coverage: NotRequired[GuardrailCoverageDict]
