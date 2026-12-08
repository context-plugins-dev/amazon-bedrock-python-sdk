from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .harness_stream_metrics import HarnessStreamMetrics, HarnessStreamMetricsDict
from .harness_token_usage import HarnessTokenUsage, HarnessTokenUsageDict


class HarnessMetadataEvent(SdkBaseModel):
    usage: HarnessTokenUsage
    metrics: HarnessStreamMetrics


class HarnessMetadataEventDict(TypedDict):
    usage: HarnessTokenUsageDict
    metrics: HarnessStreamMetricsDict
