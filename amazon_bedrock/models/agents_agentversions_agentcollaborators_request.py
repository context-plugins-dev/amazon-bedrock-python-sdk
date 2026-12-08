from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agent_descriptor import AgentDescriptor, AgentDescriptorDict
from .enums.relay_conversation_history_variant_smgolq import RelayConversationHistoryVariantSmgolqOrStr


class AgentsAgentversionsAgentcollaboratorsRequest(SdkBaseModel):
    agent_descriptor: AgentDescriptor = Field(alias="agentDescriptor")
    collaborator_name: str = Field(alias="collaboratorName")
    """A name for the collaborator."""

    collaboration_instruction: str = Field(alias="collaborationInstruction")
    """Instruction for the collaborator."""

    relay_conversation_history: Optional[RelayConversationHistoryVariantSmgolqOrStr] = Field(
        default=UNSET, alias="relayConversationHistory"
    )
    """A relay conversation history for the collaborator."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A client token."""


class AgentsAgentversionsAgentcollaboratorsRequestDict(TypedDict):
    agent_descriptor: AgentDescriptorDict
    collaborator_name: str
    collaboration_instruction: str
    relay_conversation_history: NotRequired[RelayConversationHistoryVariantSmgolqOrStr]
    client_token: NotRequired[str]
