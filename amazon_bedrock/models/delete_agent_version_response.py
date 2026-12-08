from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.agent_status_delete_agent_version_response import AgentStatusDeleteAgentVersionResponseOrStr


class DeleteAgentVersionResponse(SdkBaseModel):
    agent_id: str = Field(alias="agentId")
    """The unique identifier of the agent that the version belongs to."""

    agent_version: str = Field(alias="agentVersion")
    """The version that was deleted."""

    agent_status: AgentStatusDeleteAgentVersionResponseOrStr = Field(alias="agentStatus")
    """The status of the agent version."""


class DeleteAgentVersionResponseDict(TypedDict):
    agent_id: str
    agent_version: str
    agent_status: AgentStatusDeleteAgentVersionResponseOrStr
