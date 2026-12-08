from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_guardrail_configuration import (
    BedrockAgentGuardrailConfiguration,
    BedrockAgentGuardrailConfigurationDict,
)
from .custom_orchestration import CustomOrchestration, CustomOrchestrationDict
from .enums.agent_collaboration_agents_request import AgentCollaborationAgentsRequestOrStr
from .enums.orchestration_type_agents_request import OrchestrationTypeAgentsRequestOrStr
from .memory_configuration import MemoryConfiguration, MemoryConfigurationDict
from .prompt_override_configuration import PromptOverrideConfiguration, PromptOverrideConfigurationDict


class AgentsRequest(SdkBaseModel):
    agent_name: str = Field(alias="agentName")
    """A name for the agent that you create."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token
    matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information,
    see Ensuring idempotency."""

    instruction: Optional[str] = UNSET
    """Instructions that tell the agent what it should do and how it should interact with users."""

    foundation_model: Optional[str] = Field(default=UNSET, alias="foundationModel")
    """The identifier for the model that you want to be used for orchestration by the agent you create. The modelId to
    provide depends on the type of model or throughput that you use: If you use a base model, specify the model ID or
    its ARN. For a list of model IDs for base models, see Amazon Bedrock base model IDs (on-demand throughput) in the
    Amazon Bedrock User Guide. If you use an inference profile, specify the inference profile ID or its ARN. For a list
    of inference profile IDs, see Supported Regions and models for cross-region inference in the Amazon Bedrock User
    Guide. If you use a provisioned"""

    description: Optional[str] = UNSET
    """A description of the agent."""

    orchestration_type: Optional[OrchestrationTypeAgentsRequestOrStr] = Field(default=UNSET, alias="orchestrationType")
    """Specifies the type of orchestration strategy for the agent. This is set to DEFAULT orchestration type, by
    default."""

    custom_orchestration: Optional[CustomOrchestration] = Field(default=UNSET, alias="customOrchestration")
    idle_session_ttl_in_seconds: Optional[int] = Field(default=UNSET, alias="idleSessionTTLInSeconds")
    """The number of seconds for which Amazon Bedrock keeps information about a user's conversation with the agent. A
    user interaction remains active for the amount of time specified. If no conversation occurs during this time, the
    session expires and Amazon Bedrock deletes any data provided before the timeout."""

    agent_resource_role_arn: Optional[str] = Field(default=UNSET, alias="agentResourceRoleArn")
    """The Amazon Resource Name (ARN) of the IAM role with permissions to invoke API operations on the agent."""

    customer_encryption_key_arn: Optional[str] = Field(default=UNSET, alias="customerEncryptionKeyArn")
    """The Amazon Resource Name (ARN) of the KMS key with which to encrypt the agent."""

    tags: Optional[dict[str, str]] = UNSET
    """Any tags that you want to attach to the agent."""

    prompt_override_configuration: Optional[PromptOverrideConfiguration] = Field(
        default=UNSET, alias="promptOverrideConfiguration"
    )
    guardrail_configuration: Optional[BedrockAgentGuardrailConfiguration] = Field(
        default=UNSET, alias="guardrailConfiguration"
    )
    memory_configuration: Optional[MemoryConfiguration] = Field(default=UNSET, alias="memoryConfiguration")
    agent_collaboration: Optional[AgentCollaborationAgentsRequestOrStr] = Field(
        default=UNSET, alias="agentCollaboration"
    )
    """The agent's collaboration role."""


class AgentsRequestDict(TypedDict):
    agent_name: str
    client_token: NotRequired[str]
    instruction: NotRequired[str]
    foundation_model: NotRequired[str]
    description: NotRequired[str]
    orchestration_type: NotRequired[OrchestrationTypeAgentsRequestOrStr]
    custom_orchestration: NotRequired[CustomOrchestrationDict]
    idle_session_ttl_in_seconds: NotRequired[int]
    agent_resource_role_arn: NotRequired[str]
    customer_encryption_key_arn: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    prompt_override_configuration: NotRequired[PromptOverrideConfigurationDict]
    guardrail_configuration: NotRequired[BedrockAgentGuardrailConfigurationDict]
    memory_configuration: NotRequired[MemoryConfigurationDict]
    agent_collaboration: NotRequired[AgentCollaborationAgentsRequestOrStr]
