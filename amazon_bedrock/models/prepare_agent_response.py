from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.agent_status_prepare_agent_response import AgentStatusPrepareAgentResponseOrStr


class PrepareAgentResponse(SdkBaseModel):
    agent_id: str = Field(alias="agentId")
    """The unique identifier of the agent for which the DRAFT version was created."""

    agent_status: AgentStatusPrepareAgentResponseOrStr = Field(alias="agentStatus")
    """The status of the DRAFT version and whether it is ready for use."""

    agent_version: str = Field(alias="agentVersion")
    """The version of the agent."""

    prepared_at: RFC3339DateTime = Field(alias="preparedAt")
    """The time at which the DRAFT version of the agent was last prepared."""


class PrepareAgentResponseDict(TypedDict):
    agent_id: str
    agent_status: AgentStatusPrepareAgentResponseOrStr
    agent_version: str
    prepared_at: RFC3339DateTime
