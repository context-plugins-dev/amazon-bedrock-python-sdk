from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .execution_summary_affected_session import ExecutionSummaryAffectedSession, ExecutionSummaryAffectedSessionDict


class ExecutionSummaryCluster(SdkBaseModel):
    cluster_id: int = Field(alias="clusterId")
    """The unique identifier of the execution summary cluster."""

    name: str
    """The name of the execution pattern cluster."""

    description: str
    """A description of the execution pattern."""

    affected_session_count: int = Field(alias="affectedSessionCount")
    """The number of sessions with this execution pattern."""

    affected_sessions: list[ExecutionSummaryAffectedSession] = Field(alias="affectedSessions")
    """The list of sessions with this execution pattern."""


class ExecutionSummaryClusterDict(TypedDict):
    cluster_id: int
    name: str
    description: str
    affected_session_count: int
    affected_sessions: list[ExecutionSummaryAffectedSessionDict]
