from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UserIntentAffectedSession(SdkBaseModel):
    session_id: str = Field(alias="sessionId")
    """The unique identifier of the session."""

    user_messages: list[str] = Field(alias="userMessages")
    """The user messages from this session that contributed to the intent cluster."""


class UserIntentAffectedSessionDict(TypedDict):
    session_id: str
    user_messages: list[str]
