from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_runtime_agent_action_group import (
    BedrockAgentRuntimeAgentActionGroup,
    BedrockAgentRuntimeAgentActionGroupDict,
)
from .bedrock_agent_runtime_knowledge_base import BedrockAgentRuntimeKnowledgeBase, BedrockAgentRuntimeKnowledgeBaseDict
from .collaborator_configuration import CollaboratorConfiguration, CollaboratorConfigurationDict
from .enums.agent_collaboration_collaborator import AgentCollaborationCollaboratorOrStr
from .guardrail_configuration_with_arn import GuardrailConfigurationWithArn, GuardrailConfigurationWithArnDict
from .prompt_override_configuration import PromptOverrideConfiguration, PromptOverrideConfigurationDict


class Collaborator(SdkBaseModel):
    customer_encryption_key_arn: Optional[str] = Field(default=UNSET, alias="customerEncryptionKeyArn")
    """The Amazon Resource Name (ARN) of the AWS KMS key that encrypts the inline collaborator."""

    foundation_model: str = Field(alias="foundationModel")
    """The foundation model used by the inline collaborator agent."""

    instruction: str
    """Instruction that tell the inline collaborator agent what it should do and how it should interact with users."""

    idle_session_ttl_in_seconds: Optional[int] = Field(default=UNSET, alias="idleSessionTTLInSeconds")
    """The number of seconds for which the Amazon Bedrock keeps information about the user's conversation with the
    inline collaborator agent. A user interaction remains active for the amount of time specified. If no conversation
    occurs during this time, the session expires and Amazon Bedrock deletes any data provided before the timeout."""

    action_groups: Optional[list[BedrockAgentRuntimeAgentActionGroup]] = Field(default=UNSET, alias="actionGroups")
    """List of action groups with each action group defining tasks the inline collaborator agent needs to carry out."""

    knowledge_bases: Optional[list[BedrockAgentRuntimeKnowledgeBase]] = Field(default=UNSET, alias="knowledgeBases")
    """Knowledge base associated with the inline collaborator agent."""

    guardrail_configuration: Optional[GuardrailConfigurationWithArn] = Field(
        default=UNSET, alias="guardrailConfiguration"
    )
    prompt_override_configuration: Optional[PromptOverrideConfiguration] = Field(
        default=UNSET, alias="promptOverrideConfiguration"
    )
    agent_collaboration: Optional[AgentCollaborationCollaboratorOrStr] = Field(
        default=UNSET, alias="agentCollaboration"
    )
    """Defines how the inline supervisor agent handles information across multiple collaborator agents to coordinate a
    final response."""

    collaborator_configurations: Optional[list[CollaboratorConfiguration]] = Field(
        default=UNSET, alias="collaboratorConfigurations"
    )
    """Settings of the collaborator agent."""

    agent_name: Optional[str] = Field(default=UNSET, alias="agentName")
    """Name of the inline collaborator agent which must be the same name as specified for collaboratorName."""


class CollaboratorDict(TypedDict):
    customer_encryption_key_arn: NotRequired[str]
    foundation_model: str
    instruction: str
    idle_session_ttl_in_seconds: NotRequired[int]
    action_groups: NotRequired[list[BedrockAgentRuntimeAgentActionGroupDict]]
    knowledge_bases: NotRequired[list[BedrockAgentRuntimeKnowledgeBaseDict]]
    guardrail_configuration: NotRequired[GuardrailConfigurationWithArnDict]
    prompt_override_configuration: NotRequired[PromptOverrideConfigurationDict]
    agent_collaboration: NotRequired[AgentCollaborationCollaboratorOrStr]
    collaborator_configurations: NotRequired[list[CollaboratorConfigurationDict]]
    agent_name: NotRequired[str]
