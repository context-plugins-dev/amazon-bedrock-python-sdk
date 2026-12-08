from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class HarnessStreamMetrics(SdkBaseModel):
    latency_ms: int = Field(alias="latencyMs")
    """The end-to-end latency of the invocation in milliseconds."""


class HarnessStreamMetricsDict(TypedDict):
    latency_ms: int
