from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class MemorySessionSummary(SdkBaseModel):
    memory_id: Optional[str] = Field(default=UNSET, alias="memoryId")
    """The unique identifier of the memory where the session summary is stored."""

    session_id: Optional[str] = Field(default=UNSET, alias="sessionId")
    """The identifier for this session."""

    session_start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="sessionStartTime")
    """The start time for this session."""

    session_expiry_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="sessionExpiryTime")
    """The time when the memory duration for the session is set to end."""

    summary_text: Optional[str] = Field(default=UNSET, alias="summaryText")
    """The summarized text for this session."""


class MemorySessionSummaryDict(TypedDict):
    memory_id: NotRequired[str]
    session_id: NotRequired[str]
    session_start_time: NotRequired[RFC3339DateTime]
    session_expiry_time: NotRequired[RFC3339DateTime]
    summary_text: NotRequired[str]
