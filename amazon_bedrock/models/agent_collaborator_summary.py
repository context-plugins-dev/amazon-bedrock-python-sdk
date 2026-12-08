from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .agent_descriptor import AgentDescriptor, AgentDescriptorDict
from .enums.relay_conversation_history import RelayConversationHistoryOrStr


class AgentCollaboratorSummary(SdkBaseModel):
    agent_id: str = Field(alias="agentId")
    """The collaborator's agent ID."""

    agent_version: str = Field(alias="agentVersion")
    """The collaborator's agent version."""

    collaborator_id: str = Field(alias="collaboratorId")
    """The collaborator's ID."""

    agent_descriptor: AgentDescriptor = Field(alias="agentDescriptor")
    collaboration_instruction: str = Field(alias="collaborationInstruction")
    """The collaborator's collaboration instruction."""

    relay_conversation_history: RelayConversationHistoryOrStr = Field(alias="relayConversationHistory")
    """The collaborator's relay conversation history."""

    collaborator_name: str = Field(alias="collaboratorName")
    """The collaborator's name."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """When the collaborator was created."""

    last_updated_at: RFC3339DateTime = Field(alias="lastUpdatedAt")
    """When the collaborator was last updated."""


class AgentCollaboratorSummaryDict(TypedDict):
    agent_id: str
    agent_version: str
    collaborator_id: str
    agent_descriptor: AgentDescriptorDict
    collaboration_instruction: str
    relay_conversation_history: RelayConversationHistoryOrStr
    collaborator_name: str
    created_at: RFC3339DateTime
    last_updated_at: RFC3339DateTime
