from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SessionConfig(SdkBaseModel):
    session_timeout_minutes: int = Field(alias="sessionTimeoutMinutes")
    """The number of minutes of inactivity after which an agent session is considered complete and ready for evaluation.
    Default is 15 minutes."""


class SessionConfigDict(TypedDict):
    session_timeout_minutes: int
