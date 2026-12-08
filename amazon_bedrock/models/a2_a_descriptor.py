from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .agent_card_definition import AgentCardDefinition, AgentCardDefinitionDict


class A2ADescriptor(SdkBaseModel):
    agent_card: AgentCardDefinition = Field(alias="agentCard")


class A2ADescriptorDict(TypedDict):
    agent_card: AgentCardDefinitionDict
