from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .session_filter_config import SessionFilterConfig, SessionFilterConfigDict
from .session_trace_ids import SessionTraceIds, SessionTraceIdsDict


class CloudWatchFilterConfig(SdkBaseModel):
    session_ids: Optional[list[str]] = Field(default=UNSET, alias="sessionIds")
    """A list of specific session IDs to evaluate. If specified, only these sessions are included in the evaluation."""

    time_range: Optional[SessionFilterConfig] = Field(default=UNSET, alias="timeRange")
    session_trace_ids: Optional[list[SessionTraceIds]] = Field(default=UNSET, alias="sessionTraceIds")
    """A list of session and trace ID pairs that restrict evaluation to specific traces within a session. If specified,
    only the listed traces are evaluated instead of the entire session."""


class CloudWatchFilterConfigDict(TypedDict):
    session_ids: NotRequired[list[str]]
    time_range: NotRequired[SessionFilterConfigDict]
    session_trace_ids: NotRequired[list[SessionTraceIdsDict]]
