from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .agent_action_group import AgentActionGroup, AgentActionGroupDict


class UpdateAgentActionGroupResponse(SdkBaseModel):
    agent_action_group: AgentActionGroup = Field(alias="agentActionGroup")


class UpdateAgentActionGroupResponseDict(TypedDict):
    agent_action_group: AgentActionGroupDict
