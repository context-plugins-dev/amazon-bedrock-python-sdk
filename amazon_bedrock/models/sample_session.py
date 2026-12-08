from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .session_finding import SessionFinding, SessionFindingDict


class SampleSession(SdkBaseModel):
    session_id: str = Field(alias="sessionId")
    """The unique identifier of the session."""

    last_seen_at: Optional[str] = Field(default=UNSET, alias="lastSeenAt")
    """The latest timestamp observed for the session in the batch evaluation input."""

    findings: Optional[list[SessionFinding]] = UNSET
    """The failures found in the session that belong to the insight or root cause, up to 10."""


class SampleSessionDict(TypedDict):
    session_id: str
    last_seen_at: NotRequired[str]
    findings: NotRequired[list[SessionFindingDict]]
