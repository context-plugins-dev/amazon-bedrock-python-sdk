from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BedrockAgentcoreSessionSummary(SdkBaseModel):
    session_id: str = Field(alias="sessionId")
    """The unique identifier of the session."""

    actor_id: str = Field(alias="actorId")
    """The identifier of the actor associated with the session."""

    created_at: str = Field(alias="createdAt")
    """The timestamp when the session was created."""


class BedrockAgentcoreSessionSummaryDict(TypedDict):
    session_id: str
    actor_id: str
    created_at: str
