from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .user_intent_affected_session import UserIntentAffectedSession, UserIntentAffectedSessionDict


class UserIntentCluster(SdkBaseModel):
    cluster_id: int = Field(alias="clusterId")
    """The unique identifier of the user intent cluster."""

    name: str
    """The name of the user intent cluster."""

    description: str
    """A description of the user intent pattern."""

    affected_session_count: int = Field(alias="affectedSessionCount")
    """The number of sessions with this user intent."""

    affected_sessions: list[UserIntentAffectedSession] = Field(alias="affectedSessions")
    """The list of sessions with this user intent."""


class UserIntentClusterDict(TypedDict):
    cluster_id: int
    name: str
    description: str
    affected_session_count: int
    affected_sessions: list[UserIntentAffectedSessionDict]
