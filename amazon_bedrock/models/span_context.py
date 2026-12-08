from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SpanContext(SdkBaseModel):
    session_id: str = Field(alias="sessionId")
    """The unique identifier of the session containing this span. Sessions represent complete conversation flows and are
    detected using configurable SessionTimeoutMinutes (default 15 minutes)."""

    trace_id: Optional[str] = Field(default=UNSET, alias="traceId")
    """The unique identifier of the trace containing this span. Traces represent individual request-response
    interactions within a session and group related spans together."""

    span_id: Optional[str] = Field(default=UNSET, alias="spanId")
    """The unique identifier of the specific span being referenced. Spans represent individual operations like tool
    calls, model invocations, or other discrete actions within the agent's execution."""


class SpanContextDict(TypedDict):
    session_id: str
    trace_id: NotRequired[str]
    span_id: NotRequired[str]
