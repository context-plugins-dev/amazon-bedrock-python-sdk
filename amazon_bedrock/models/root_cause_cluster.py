from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .affected_session import AffectedSession, AffectedSessionDict


class RootCauseCluster(SdkBaseModel):
    cluster_id: int = Field(alias="clusterId")
    """The unique identifier of the root cause cluster."""

    name: str
    """The name of the root cause cluster."""

    root_cause: str = Field(alias="rootCause")
    """The root cause explanation for this cluster of failures."""

    recommendation: str
    """The recommended fix for this root cause."""

    affected_session_count: int = Field(alias="affectedSessionCount")
    """The number of sessions affected by this root cause."""

    affected_sessions: list[AffectedSession] = Field(alias="affectedSessions")
    """The list of sessions affected by this root cause."""


class RootCauseClusterDict(TypedDict):
    cluster_id: int
    name: str
    root_cause: str
    recommendation: str
    affected_session_count: int
    affected_sessions: list[AffectedSessionDict]
