from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .agent_descriptor import AgentDescriptor, AgentDescriptorDict
from .enums.relay_conversation_history import RelayConversationHistoryOrStr


class AgentCollaborator(SdkBaseModel):
    agent_id: str = Field(alias="agentId")
    """The collaborator's agent ID."""

    agent_version: str = Field(alias="agentVersion")
    """The collaborator's agent version."""

    agent_descriptor: AgentDescriptor = Field(alias="agentDescriptor")
    collaborator_id: str = Field(alias="collaboratorId")
    """The collaborator's collaborator ID."""

    collaboration_instruction: str = Field(alias="collaborationInstruction")
    """The collaborator's instructions."""

    collaborator_name: str = Field(alias="collaboratorName")
    """The collaborator's collaborator name."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """When the collaborator was created."""

    last_updated_at: RFC3339DateTime = Field(alias="lastUpdatedAt")
    """When the collaborator was updated."""

    relay_conversation_history: Optional[RelayConversationHistoryOrStr] = Field(
        default=UNSET, alias="relayConversationHistory"
    )
    """The collaborator's relay conversation history."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """The collaborator's client token."""


class AgentCollaboratorDict(TypedDict):
    agent_id: str
    agent_version: str
    agent_descriptor: AgentDescriptorDict
    collaborator_id: str
    collaboration_instruction: str
    collaborator_name: str
    created_at: RFC3339DateTime
    last_updated_at: RFC3339DateTime
    relay_conversation_history: NotRequired[RelayConversationHistoryOrStr]
    client_token: NotRequired[str]
