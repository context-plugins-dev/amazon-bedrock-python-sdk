from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .sample_session import SampleSession, SampleSessionDict


class InsightRootCause(SdkBaseModel):
    name: str
    """A generated label for the root cause."""

    explanation: str
    """An explanation of how the root cause leads to the failures in the insight."""

    affected_session_count: Optional[int] = Field(default=UNSET, alias="affectedSessionCount")
    """The number of distinct sessions affected by the root cause. A session can be affected by more than one root cause
    of the same insight."""

    suggested_fix: Optional[str] = Field(default=UNSET, alias="suggestedFix")
    """A suggested change to the agent that addresses the root cause."""

    sample_sessions: Optional[list[SampleSession]] = Field(default=UNSET, alias="sampleSessions")
    """A sample of up to 10 sessions affected by the root cause."""


class InsightRootCauseDict(TypedDict):
    name: str
    explanation: str
    affected_session_count: NotRequired[int]
    suggested_fix: NotRequired[str]
    sample_sessions: NotRequired[list[SampleSessionDict]]
