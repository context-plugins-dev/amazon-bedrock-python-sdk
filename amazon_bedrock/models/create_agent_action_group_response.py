from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .agent_action_group import AgentActionGroup, AgentActionGroupDict


class CreateAgentActionGroupResponse(SdkBaseModel):
    agent_action_group: AgentActionGroup = Field(alias="agentActionGroup")


class CreateAgentActionGroupResponseDict(TypedDict):
    agent_action_group: AgentActionGroupDict
