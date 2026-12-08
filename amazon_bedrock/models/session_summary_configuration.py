from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SessionSummaryConfiguration(SdkBaseModel):
    max_recent_sessions: Optional[int] = Field(default=UNSET, alias="maxRecentSessions")
    """Maximum number of recent session summaries to include in the agent's prompt context."""


class SessionSummaryConfigurationDict(TypedDict):
    max_recent_sessions: NotRequired[int]
