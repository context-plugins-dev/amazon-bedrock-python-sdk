from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .memory_session_summary import MemorySessionSummary, MemorySessionSummaryDict


class Memory(SdkBaseModel):
    """Exactly one member is set."""

    session_summary: Optional[MemorySessionSummary] = Field(default=UNSET, alias="sessionSummary")


class MemoryDict(TypedDict):
    session_summary: NotRequired[MemorySessionSummaryDict]
