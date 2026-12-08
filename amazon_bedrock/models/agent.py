from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .bedrock_agent_guardrail_configuration import (
    BedrockAgentGuardrailConfiguration,
    BedrockAgentGuardrailConfigurationDict,
)
from .custom_orchestration import CustomOrchestration, CustomOrchestrationDict
from .enums.agent_collaboration import AgentCollaborationOrStr
from .enums.agent_status import AgentStatusOrStr
from .enums.orchestration_type import OrchestrationTypeOrStr
from .memory_configuration import MemoryConfiguration, MemoryConfigurationDict
from .prompt_override_configuration import PromptOverrideConfiguration, PromptOverrideConfigurationDict


class Agent(SdkBaseModel):
    agent_id: str = Field(alias="agentId")
    """The unique identifier of the agent."""

    agent_name: str = Field(alias="agentName")
    """The name of the agent."""

    agent_arn: str = Field(alias="agentArn")
    """The Amazon Resource Name (ARN) of the agent."""

    agent_version: str = Field(alias="agentVersion")
    """The version of the agent."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token
    matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information,
    see Ensuring idempotency."""

    instruction: Optional[str] = UNSET
    """Instructions that tell the agent what it should do and how it should interact with users."""

    agent_status: AgentStatusOrStr = Field(alias="agentStatus")
    """The status of the agent and whether it is ready for use. The following statuses are possible: CREATING – The
    agent is being created. PREPARING – The agent is being prepared. PREPARED – The agent is prepared and ready to be
    invoked. NOT_PREPARED – The agent has been created but not yet prepared. FAILED – The agent API operation failed.
    UPDATING – The agent is being updated. DELETING – The agent is being deleted."""

    foundation_model: Optional[str] = Field(default=UNSET, alias="foundationModel")
    """The foundation model used for orchestration by the agent."""

    description: Optional[str] = UNSET
    """The description of the agent."""

    orchestration_type: Optional[OrchestrationTypeOrStr] = Field(default=UNSET, alias="orchestrationType")
    """Specifies the orchestration strategy for the agent."""

    custom_orchestration: Optional[CustomOrchestration] = Field(default=UNSET, alias="customOrchestration")
    idle_session_ttl_in_seconds: int = Field(alias="idleSessionTTLInSeconds")
    """The number of seconds for which Amazon Bedrock keeps information about a user's conversation with the agent. A
    user interaction remains active for the amount of time specified. If no conversation occurs during this time, the
    session expires and Amazon Bedrock deletes any data provided before the timeout."""

    agent_resource_role_arn: str = Field(alias="agentResourceRoleArn")
    """The Amazon Resource Name (ARN) of the IAM role with permissions to invoke API operations on the agent."""

    customer_encryption_key_arn: Optional[str] = Field(default=UNSET, alias="customerEncryptionKeyArn")
    """The Amazon Resource Name (ARN) of the KMS key that encrypts the agent."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The time at which the agent was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The time at which the agent was last updated."""

    prepared_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="preparedAt")
    """The time at which the agent was last prepared."""

    failure_reasons: Optional[list[str]] = Field(default=UNSET, alias="failureReasons")
    """Contains reasons that the agent-related API that you invoked failed."""

    recommended_actions: Optional[list[str]] = Field(default=UNSET, alias="recommendedActions")
    """Contains recommended actions to take for the agent-related API that you invoked to succeed."""

    prompt_override_configuration: Optional[PromptOverrideConfiguration] = Field(
        default=UNSET, alias="promptOverrideConfiguration"
    )
    guardrail_configuration: Optional[BedrockAgentGuardrailConfiguration] = Field(
        default=UNSET, alias="guardrailConfiguration"
    )
    memory_configuration: Optional[MemoryConfiguration] = Field(default=UNSET, alias="memoryConfiguration")
    agent_collaboration: Optional[AgentCollaborationOrStr] = Field(default=UNSET, alias="agentCollaboration")
    """The agent's collaboration settings."""


class AgentDict(TypedDict):
    agent_id: str
    agent_name: str
    agent_arn: str
    agent_version: str
    client_token: NotRequired[str]
    instruction: NotRequired[str]
    agent_status: AgentStatusOrStr
    foundation_model: NotRequired[str]
    description: NotRequired[str]
    orchestration_type: NotRequired[OrchestrationTypeOrStr]
    custom_orchestration: NotRequired[CustomOrchestrationDict]
    idle_session_ttl_in_seconds: int
    agent_resource_role_arn: str
    customer_encryption_key_arn: NotRequired[str]
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    prepared_at: NotRequired[RFC3339DateTime]
    failure_reasons: NotRequired[list[str]]
    recommended_actions: NotRequired[list[str]]
    prompt_override_configuration: NotRequired[PromptOverrideConfigurationDict]
    guardrail_configuration: NotRequired[BedrockAgentGuardrailConfigurationDict]
    memory_configuration: NotRequired[MemoryConfigurationDict]
    agent_collaboration: NotRequired[AgentCollaborationOrStr]
