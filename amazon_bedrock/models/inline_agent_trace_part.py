from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .caller import Caller, CallerDict
from .trace import Trace, TraceDict


class InlineAgentTracePart(SdkBaseModel):
    session_id: Optional[str] = Field(default=UNSET, alias="sessionId")
    """The unique identifier of the session with the agent."""

    trace: Optional[Trace] = UNSET
    """Exactly one member is set."""

    caller_chain: Optional[list[Caller]] = Field(default=UNSET, alias="callerChain")
    """The caller chain for the trace part."""

    event_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="eventTime")
    """The time that trace occurred."""

    collaborator_name: Optional[str] = Field(default=UNSET, alias="collaboratorName")
    """The collaborator name for the trace part."""


class InlineAgentTracePartDict(TypedDict):
    session_id: NotRequired[str]
    trace: NotRequired[TraceDict]
    caller_chain: NotRequired[list[CallerDict]]
    event_time: NotRequired[RFC3339DateTime]
    collaborator_name: NotRequired[str]
