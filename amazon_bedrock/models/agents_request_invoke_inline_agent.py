from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_runtime_agent_action_group import (
    BedrockAgentRuntimeAgentActionGroup,
    BedrockAgentRuntimeAgentActionGroupDict,
)
from .bedrock_agent_runtime_knowledge_base import BedrockAgentRuntimeKnowledgeBase, BedrockAgentRuntimeKnowledgeBaseDict
from .collaborator import Collaborator, CollaboratorDict
from .collaborator_configuration import CollaboratorConfiguration, CollaboratorConfigurationDict
from .custom_orchestration import CustomOrchestration, CustomOrchestrationDict
from .enums.agent_collaboration_agents_request_invoke_inline_agent import (
    AgentCollaborationAgentsRequestInvokeInlineAgentOrStr,
)
from .enums.orchestration_type_agents_request import OrchestrationTypeAgentsRequestOrStr
from .guardrail_configuration_with_arn import GuardrailConfigurationWithArn, GuardrailConfigurationWithArnDict
from .inline_bedrock_model_configurations import InlineBedrockModelConfigurations, InlineBedrockModelConfigurationsDict
from .inline_session_state import InlineSessionState, InlineSessionStateDict
from .prompt_creation_configurations import PromptCreationConfigurations, PromptCreationConfigurationsDict
from .prompt_override_configuration import PromptOverrideConfiguration, PromptOverrideConfigurationDict
from .streaming_configurations import StreamingConfigurations, StreamingConfigurationsDict


class AgentsRequestInvokeInlineAgent(SdkBaseModel):
    customer_encryption_key_arn: Optional[str] = Field(default=UNSET, alias="customerEncryptionKeyArn")
    """The Amazon Resource Name (ARN) of the Amazon Web Services KMS key to use to encrypt your inline agent."""

    foundation_model: str = Field(alias="foundationModel")
    """The model identifier (ID) of the model to use for orchestration by the inline agent. For example,
    meta.llama3-1-70b-instruct-v1:0."""

    instruction: str
    """The instructions that tell the inline agent what it should do and how it should interact with users."""

    idle_session_ttl_in_seconds: Optional[int] = Field(default=UNSET, alias="idleSessionTTLInSeconds")
    """The number of seconds for which the inline agent should maintain session information. After this time expires,
    the subsequent InvokeInlineAgent request begins a new session. A user interaction remains active for the amount of
    time specified. If no conversation occurs during this time, the session expires and the data provided before the
    timeout is deleted."""

    action_groups: Optional[list[BedrockAgentRuntimeAgentActionGroup]] = Field(default=UNSET, alias="actionGroups")
    """A list of action groups with each action group defining the action the inline agent needs to carry out."""

    knowledge_bases: Optional[list[BedrockAgentRuntimeKnowledgeBase]] = Field(default=UNSET, alias="knowledgeBases")
    """Contains information of the knowledge bases to associate with."""

    guardrail_configuration: Optional[GuardrailConfigurationWithArn] = Field(
        default=UNSET, alias="guardrailConfiguration"
    )
    prompt_override_configuration: Optional[PromptOverrideConfiguration] = Field(
        default=UNSET, alias="promptOverrideConfiguration"
    )
    agent_collaboration: Optional[AgentCollaborationAgentsRequestInvokeInlineAgentOrStr] = Field(
        default=UNSET, alias="agentCollaboration"
    )
    """Defines how the inline collaborator agent handles information across multiple collaborator agents to coordinate a
    final response. The inline collaborator agent can also be the supervisor."""

    collaborator_configurations: Optional[list[CollaboratorConfiguration]] = Field(
        default=UNSET, alias="collaboratorConfigurations"
    )
    """Settings for an inline agent collaborator called with InvokeInlineAgent."""

    agent_name: Optional[str] = Field(default=UNSET, alias="agentName")
    """The name for the agent."""

    end_session: Optional[bool] = Field(default=UNSET, alias="endSession")
    """Specifies whether to end the session with the inline agent or not."""

    enable_trace: Optional[bool] = Field(default=UNSET, alias="enableTrace")
    """Specifies whether to turn on the trace or not to track the agent's reasoning process. For more information, see
    Using trace."""

    input_text: Optional[str] = Field(default=UNSET, alias="inputText")
    """The prompt text to send to the agent. If you include returnControlInvocationResults in the sessionState field,
    the inputText field will be ignored."""

    streaming_configurations: Optional[StreamingConfigurations] = Field(default=UNSET, alias="streamingConfigurations")
    prompt_creation_configurations: Optional[PromptCreationConfigurations] = Field(
        default=UNSET, alias="promptCreationConfigurations"
    )
    inline_session_state: Optional[InlineSessionState] = Field(default=UNSET, alias="inlineSessionState")
    collaborators: Optional[list[Collaborator]] = UNSET
    """List of collaborator inline agents."""

    bedrock_model_configurations: Optional[InlineBedrockModelConfigurations] = Field(
        default=UNSET, alias="bedrockModelConfigurations"
    )
    orchestration_type: Optional[OrchestrationTypeAgentsRequestOrStr] = Field(default=UNSET, alias="orchestrationType")
    """Specifies the type of orchestration strategy for the agent. This is set to DEFAULT orchestration type, by
    default."""

    custom_orchestration: Optional[CustomOrchestration] = Field(default=UNSET, alias="customOrchestration")


class AgentsRequestInvokeInlineAgentDict(TypedDict):
    customer_encryption_key_arn: NotRequired[str]
    foundation_model: str
    instruction: str
    idle_session_ttl_in_seconds: NotRequired[int]
    action_groups: NotRequired[list[BedrockAgentRuntimeAgentActionGroupDict]]
    knowledge_bases: NotRequired[list[BedrockAgentRuntimeKnowledgeBaseDict]]
    guardrail_configuration: NotRequired[GuardrailConfigurationWithArnDict]
    prompt_override_configuration: NotRequired[PromptOverrideConfigurationDict]
    agent_collaboration: NotRequired[AgentCollaborationAgentsRequestInvokeInlineAgentOrStr]
    collaborator_configurations: NotRequired[list[CollaboratorConfigurationDict]]
    agent_name: NotRequired[str]
    end_session: NotRequired[bool]
    enable_trace: NotRequired[bool]
    input_text: NotRequired[str]
    streaming_configurations: NotRequired[StreamingConfigurationsDict]
    prompt_creation_configurations: NotRequired[PromptCreationConfigurationsDict]
    inline_session_state: NotRequired[InlineSessionStateDict]
    collaborators: NotRequired[list[CollaboratorDict]]
    bedrock_model_configurations: NotRequired[InlineBedrockModelConfigurationsDict]
    orchestration_type: NotRequired[OrchestrationTypeAgentsRequestOrStr]
    custom_orchestration: NotRequired[CustomOrchestrationDict]
