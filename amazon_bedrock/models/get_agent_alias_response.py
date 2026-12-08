from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .agent_alias import AgentAlias, AgentAliasDict


class GetAgentAliasResponse(SdkBaseModel):
    agent_alias: AgentAlias = Field(alias="agentAlias")


class GetAgentAliasResponseDict(TypedDict):
    agent_alias: AgentAliasDict
