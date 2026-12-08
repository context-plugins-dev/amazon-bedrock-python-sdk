from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AgenticRetrieveMemorySessionBinding(SdkBaseModel):
    actor_id: str = Field(alias="actorId")
    """The identifier of the end user or agent that the session belongs to. This identifier scopes session history so
    that one actor's history is never returned for another. You are responsible for sending the correct actor value."""

    session_id: str = Field(alias="sessionId")
    """The identifier of the session to restore and continue. You are responsible for sending the correct session
    value."""


class AgenticRetrieveMemorySessionBindingDict(TypedDict):
    actor_id: str
    session_id: str
