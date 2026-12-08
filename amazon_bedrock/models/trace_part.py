from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .caller import Caller, CallerDict
from .trace import Trace, TraceDict


class TracePart(SdkBaseModel):
    session_id: Optional[str] = Field(default=UNSET, alias="sessionId")
    """The unique identifier of the session with the agent."""

    trace: Optional[Trace] = UNSET
    """Exactly one member is set."""

    caller_chain: Optional[list[Caller]] = Field(default=UNSET, alias="callerChain")
    """The part's caller chain."""

    event_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="eventTime")
    """The time of the trace."""

    collaborator_name: Optional[str] = Field(default=UNSET, alias="collaboratorName")
    """The part's collaborator name."""

    agent_id: Optional[str] = Field(default=UNSET, alias="agentId")
    """The unique identifier of the agent."""

    agent_alias_id: Optional[str] = Field(default=UNSET, alias="agentAliasId")
    """The unique identifier of the alias of the agent."""

    agent_version: Optional[str] = Field(default=UNSET, alias="agentVersion")
    """The version of the agent."""


class TracePartDict(TypedDict):
    session_id: NotRequired[str]
    trace: NotRequired[TraceDict]
    caller_chain: NotRequired[list[CallerDict]]
    event_time: NotRequired[RFC3339DateTime]
    collaborator_name: NotRequired[str]
    agent_id: NotRequired[str]
    agent_alias_id: NotRequired[str]
    agent_version: NotRequired[str]
