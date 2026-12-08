from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .agent import Agent, AgentDict


class UpdateAgentResponse(SdkBaseModel):
    agent: Agent


class UpdateAgentResponseDict(TypedDict):
    agent: AgentDict
