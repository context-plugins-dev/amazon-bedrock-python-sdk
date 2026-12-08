from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .agent_version import AgentVersion, AgentVersionDict


class GetAgentVersionResponse(SdkBaseModel):
    agent_version: AgentVersion = Field(alias="agentVersion")


class GetAgentVersionResponseDict(TypedDict):
    agent_version: AgentVersionDict
