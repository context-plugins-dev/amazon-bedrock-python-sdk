from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .agent import Agent, AgentDict


class GetAgentResponse(SdkBaseModel):
    agent: Agent


class GetAgentResponseDict(TypedDict):
    agent: AgentDict
