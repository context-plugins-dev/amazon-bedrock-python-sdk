from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .agent_alias import AgentAlias, AgentAliasDict


class UpdateAgentAliasResponse(SdkBaseModel):
    agent_alias: AgentAlias = Field(alias="agentAlias")


class UpdateAgentAliasResponseDict(TypedDict):
    agent_alias: AgentAliasDict
