from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TimeBasedTrigger(SdkBaseModel):
    idle_session_timeout: Optional[int] = Field(default=UNSET, alias="idleSessionTimeout")
    """Idle session timeout (seconds) that triggers memory processing."""


class TimeBasedTriggerDict(TypedDict):
    idle_session_timeout: NotRequired[int]
