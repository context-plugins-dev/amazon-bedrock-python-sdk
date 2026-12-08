from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetAgentCardResponse(SdkBaseModel):
    runtime_session_id: Optional[str] = Field(default=UNSET, alias="runtimeSessionId")
    """The ID of the session associated with the AgentCore Runtime agent."""

    agent_card: dict[str, Any] = Field(alias="agentCard")
    """An agent card document that contains metadata and capabilities for an AgentCore Runtime agent."""

    status_code: Optional[int] = Field(default=UNSET, alias="statusCode")
    """The status code of the request."""


class GetAgentCardResponseDict(TypedDict):
    runtime_session_id: NotRequired[str]
    agent_card: dict[str, Any]
    status_code: NotRequired[int]
