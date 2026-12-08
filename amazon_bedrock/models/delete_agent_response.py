from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.agent_status_variant_bhalsf import AgentStatusVariantBhalsfOrStr


class DeleteAgentResponse(SdkBaseModel):
    agent_id: str = Field(alias="agentId")
    """The unique identifier of the agent that was deleted."""

    agent_status: AgentStatusVariantBhalsfOrStr = Field(alias="agentStatus")
    """The status of the agent."""


class DeleteAgentResponseDict(TypedDict):
    agent_id: str
    agent_status: AgentStatusVariantBhalsfOrStr
