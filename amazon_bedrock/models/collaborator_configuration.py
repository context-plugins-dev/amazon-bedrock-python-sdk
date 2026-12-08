from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.relay_conversation_history_amazon_bedrock_agents_api import (
    RelayConversationHistoryAmazonBedrockAgentsApiOrStr,
)


class CollaboratorConfiguration(SdkBaseModel):
    collaborator_name: str = Field(alias="collaboratorName")
    """Name of the inline collaborator agent which must be the same name as specified for agentName."""

    collaborator_instruction: str = Field(alias="collaboratorInstruction")
    """Instructions that tell the inline collaborator agent what it should do and how it should interact with users."""

    agent_alias_arn: Optional[str] = Field(default=UNSET, alias="agentAliasArn")
    """The Amazon Resource Name (ARN) of the inline collaborator agent."""

    relay_conversation_history: Optional[RelayConversationHistoryAmazonBedrockAgentsApiOrStr] = Field(
        default=UNSET, alias="relayConversationHistory"
    )
    """A relay conversation history for the inline collaborator agent."""


class CollaboratorConfigurationDict(TypedDict):
    collaborator_name: str
    collaborator_instruction: str
    agent_alias_arn: NotRequired[str]
    relay_conversation_history: NotRequired[RelayConversationHistoryAmazonBedrockAgentsApiOrStr]
