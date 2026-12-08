from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agentcore_control_agent_card_definition import (
    BedrockAgentcoreControlAgentCardDefinition,
    BedrockAgentcoreControlAgentCardDefinitionDict,
)


class BedrockAgentcoreControlA2ADescriptor(SdkBaseModel):
    agent_card: Optional[BedrockAgentcoreControlAgentCardDefinition] = Field(default=UNSET, alias="agentCard")


class BedrockAgentcoreControlA2ADescriptorDict(TypedDict):
    agent_card: NotRequired[BedrockAgentcoreControlAgentCardDefinitionDict]
