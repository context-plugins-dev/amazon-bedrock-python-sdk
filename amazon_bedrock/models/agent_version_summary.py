from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .bedrock_agent_guardrail_configuration import (
    BedrockAgentGuardrailConfiguration,
    BedrockAgentGuardrailConfigurationDict,
)
from .enums.agent_status_agent_version_summary import AgentStatusAgentVersionSummaryOrStr


class AgentVersionSummary(SdkBaseModel):
    agent_name: str = Field(alias="agentName")
    """The name of the agent to which the version belongs."""

    agent_status: AgentStatusAgentVersionSummaryOrStr = Field(alias="agentStatus")
    """The status of the agent to which the version belongs."""

    agent_version: str = Field(alias="agentVersion")
    """The version of the agent."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The time at which the version was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The time at which the version was last updated."""

    description: Optional[str] = UNSET
    """The description of the version of the agent."""

    guardrail_configuration: Optional[BedrockAgentGuardrailConfiguration] = Field(
        default=UNSET, alias="guardrailConfiguration"
    )


class AgentVersionSummaryDict(TypedDict):
    agent_name: str
    agent_status: AgentStatusAgentVersionSummaryOrStr
    agent_version: str
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    description: NotRequired[str]
    guardrail_configuration: NotRequired[BedrockAgentGuardrailConfigurationDict]
