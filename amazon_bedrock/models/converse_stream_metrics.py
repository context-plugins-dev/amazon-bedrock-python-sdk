from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ConverseStreamMetrics(SdkBaseModel):
    latency_ms: int = Field(alias="latencyMs")
    """The latency for the streaming request, in milliseconds."""


class ConverseStreamMetricsDict(TypedDict):
    latency_ms: int
