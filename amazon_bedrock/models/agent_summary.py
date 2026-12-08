from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .bedrock_agent_guardrail_configuration import (
    BedrockAgentGuardrailConfiguration,
    BedrockAgentGuardrailConfigurationDict,
)
from .enums.agent_status_variant_bhalsf import AgentStatusVariantBhalsfOrStr


class AgentSummary(SdkBaseModel):
    agent_id: str = Field(alias="agentId")
    """The unique identifier of the agent."""

    agent_name: str = Field(alias="agentName")
    """The name of the agent."""

    agent_status: AgentStatusVariantBhalsfOrStr = Field(alias="agentStatus")
    """The status of the agent."""

    description: Optional[str] = UNSET
    """The description of the agent."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The time at which the agent was last updated."""

    latest_agent_version: Optional[str] = Field(default=UNSET, alias="latestAgentVersion")
    """The latest version of the agent."""

    guardrail_configuration: Optional[BedrockAgentGuardrailConfiguration] = Field(
        default=UNSET, alias="guardrailConfiguration"
    )


class AgentSummaryDict(TypedDict):
    agent_id: str
    agent_name: str
    agent_status: AgentStatusVariantBhalsfOrStr
    description: NotRequired[str]
    updated_at: RFC3339DateTime
    latest_agent_version: NotRequired[str]
    guardrail_configuration: NotRequired[BedrockAgentGuardrailConfigurationDict]
