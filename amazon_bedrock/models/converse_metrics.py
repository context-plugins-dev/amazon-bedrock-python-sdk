from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ConverseMetrics(SdkBaseModel):
    latency_ms: int = Field(alias="latencyMs")
    """The latency of the call to Converse, in milliseconds."""


class ConverseMetricsDict(TypedDict):
    latency_ms: int
