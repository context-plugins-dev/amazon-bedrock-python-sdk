from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .agent import Agent, AgentDict


class CreateAgentResponse(SdkBaseModel):
    agent: Agent


class CreateAgentResponseDict(TypedDict):
    agent: AgentDict
