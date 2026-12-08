from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .insights_failure_signal import InsightsFailureSignal, InsightsFailureSignalDict


class FailureSpanDetail(SdkBaseModel):
    span_id: str = Field(alias="spanId")
    """The unique identifier of the span where the failure occurred."""

    trace_id: str = Field(alias="traceId")
    """The trace identifier associated with the failure span."""

    signals: list[InsightsFailureSignal]
    """The failure signals detected in this span."""


class FailureSpanDetailDict(TypedDict):
    span_id: str
    trace_id: str
    signals: list[InsightsFailureSignalDict]
