from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .agent_alias import AgentAlias, AgentAliasDict


class CreateAgentAliasResponse(SdkBaseModel):
    agent_alias: AgentAlias = Field(alias="agentAlias")


class CreateAgentAliasResponseDict(TypedDict):
    agent_alias: AgentAliasDict
