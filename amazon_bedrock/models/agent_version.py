from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .bedrock_agent_guardrail_configuration import (
    BedrockAgentGuardrailConfiguration,
    BedrockAgentGuardrailConfigurationDict,
)
from .enums.agent_collaboration import AgentCollaborationOrStr
from .enums.agent_status_amazon_bedrock_agentversions_api import AgentStatusAmazonBedrockAgentversionsApiOrStr
from .memory_configuration import MemoryConfiguration, MemoryConfigurationDict
from .prompt_override_configuration import PromptOverrideConfiguration, PromptOverrideConfigurationDict


class AgentVersion(SdkBaseModel):
    agent_id: str = Field(alias="agentId")
    """The unique identifier of the agent that the version belongs to."""

    agent_name: str = Field(alias="agentName")
    """The name of the agent that the version belongs to."""

    agent_arn: str = Field(alias="agentArn")
    """The Amazon Resource Name (ARN) of the agent that the version belongs to."""

    version: str
    """The version number."""

    instruction: Optional[str] = UNSET
    """The instructions provided to the agent."""

    agent_status: AgentStatusAmazonBedrockAgentversionsApiOrStr = Field(alias="agentStatus")
    """The status of the agent that the version belongs to."""

    foundation_model: Optional[str] = Field(default=UNSET, alias="foundationModel")
    """The foundation model that the version invokes."""

    description: Optional[str] = UNSET
    """The description of the version."""

    idle_session_ttl_in_seconds: int = Field(alias="idleSessionTTLInSeconds")
    """The number of seconds for which Amazon Bedrock keeps information about a user's conversation with the agent. A
    user interaction remains active for the amount of time specified. If no conversation occurs during this time, the
    session expires and Amazon Bedrock deletes any data provided before the timeout."""

    agent_resource_role_arn: str = Field(alias="agentResourceRoleArn")
    """The Amazon Resource Name (ARN) of the IAM role with permissions to invoke API operations on the agent."""

    customer_encryption_key_arn: Optional[str] = Field(default=UNSET, alias="customerEncryptionKeyArn")
    """The Amazon Resource Name (ARN) of the KMS key that encrypts the agent."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The time at which the version was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The time at which the version was last updated."""

    failure_reasons: Optional[list[str]] = Field(default=UNSET, alias="failureReasons")
    """A list of reasons that the API operation on the version failed."""

    recommended_actions: Optional[list[str]] = Field(default=UNSET, alias="recommendedActions")
    """A list of recommended actions to take for the failed API operation on the version to succeed."""

    prompt_override_configuration: Optional[PromptOverrideConfiguration] = Field(
        default=UNSET, alias="promptOverrideConfiguration"
    )
    guardrail_configuration: Optional[BedrockAgentGuardrailConfiguration] = Field(
        default=UNSET, alias="guardrailConfiguration"
    )
    memory_configuration: Optional[MemoryConfiguration] = Field(default=UNSET, alias="memoryConfiguration")
    agent_collaboration: Optional[AgentCollaborationOrStr] = Field(default=UNSET, alias="agentCollaboration")
    """The agent's collaboration settings."""


class AgentVersionDict(TypedDict):
    agent_id: str
    agent_name: str
    agent_arn: str
    version: str
    instruction: NotRequired[str]
    agent_status: AgentStatusAmazonBedrockAgentversionsApiOrStr
    foundation_model: NotRequired[str]
    description: NotRequired[str]
    idle_session_ttl_in_seconds: int
    agent_resource_role_arn: str
    customer_encryption_key_arn: NotRequired[str]
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    failure_reasons: NotRequired[list[str]]
    recommended_actions: NotRequired[list[str]]
    prompt_override_configuration: NotRequired[PromptOverrideConfigurationDict]
    guardrail_configuration: NotRequired[BedrockAgentGuardrailConfigurationDict]
    memory_configuration: NotRequired[MemoryConfigurationDict]
    agent_collaboration: NotRequired[AgentCollaborationOrStr]
