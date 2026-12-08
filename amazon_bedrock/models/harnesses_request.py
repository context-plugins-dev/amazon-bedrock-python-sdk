from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .authorizer_configuration import AuthorizerConfiguration, AuthorizerConfigurationDict
from .harness_environment_artifact import HarnessEnvironmentArtifact, HarnessEnvironmentArtifactDict
from .harness_environment_provider_request import (
    HarnessEnvironmentProviderRequest,
    HarnessEnvironmentProviderRequestDict,
)
from .harness_hook import HarnessHook, HarnessHookDict
from .harness_memory_configuration import HarnessMemoryConfiguration, HarnessMemoryConfigurationDict
from .harness_model_configuration import HarnessModelConfiguration, HarnessModelConfigurationDict
from .harness_skill import HarnessSkill, HarnessSkillDict
from .harness_system_content_block import HarnessSystemContentBlock, HarnessSystemContentBlockDict
from .harness_tool import HarnessTool, HarnessToolDict
from .harness_truncation_configuration import HarnessTruncationConfiguration, HarnessTruncationConfigurationDict


class HarnessesRequest(SdkBaseModel):
    harness_name: str = Field(alias="harnessName")
    """The name of the harness. Must start with a letter and contain only alphanumeric characters and underscores."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure idempotency of the request."""

    execution_role_arn: str = Field(alias="executionRoleArn")
    """The ARN of the IAM role that the harness assumes when running. This role must have permissions for the services
    the agent needs to access, such as Amazon Bedrock for model invocation."""

    environment: Optional[HarnessEnvironmentProviderRequest] = UNSET
    """Exactly one member is set."""

    environment_artifact: Optional[HarnessEnvironmentArtifact] = Field(default=UNSET, alias="environmentArtifact")
    """Exactly one member is set."""

    environment_variables: Optional[dict[str, str]] = Field(default=UNSET, alias="environmentVariables")
    """Environment variables to set in the harness runtime environment."""

    authorizer_configuration: Optional[AuthorizerConfiguration] = Field(default=UNSET, alias="authorizerConfiguration")
    """Exactly one member is set."""

    model: Optional[HarnessModelConfiguration] = UNSET
    """Exactly one member is set."""

    system_prompt: Optional[list[HarnessSystemContentBlock]] = Field(default=UNSET, alias="systemPrompt")
    """The system prompt that defines the agent's behavior and instructions."""

    tools: Optional[list[HarnessTool]] = UNSET
    """The tools available to the agent, such as remote MCP servers, AgentCore Gateway, AgentCore Browser, Code
    Interpreter, or inline functions."""

    skills: Optional[list[HarnessSkill]] = UNSET
    """The skills available to the agent. Skills are bundles of files that the agent can pull into its context on
    demand."""

    allowed_tools: Optional[list[str]] = Field(default=UNSET, alias="allowedTools")
    """The tools that the agent is allowed to use. Supports glob patterns such as * for all tools, @builtin for all
    built-in tools, or @serverName/toolName for specific MCP server tools."""

    memory: Optional[HarnessMemoryConfiguration] = UNSET
    """Exactly one member is set."""

    truncation: Optional[HarnessTruncationConfiguration] = UNSET
    hooks: Optional[list[HarnessHook]] = UNSET
    """The lifecycle hooks to run at defined points in the agent loop."""

    max_iterations: Optional[int] = Field(default=UNSET, alias="maxIterations")
    """The maximum number of iterations the agent loop can execute per invocation."""

    max_tokens: Optional[int] = Field(default=UNSET, alias="maxTokens")
    """The maximum total number of output tokens the agent can generate across all model calls within a single
    invocation."""

    timeout_seconds: Optional[int] = Field(default=UNSET, alias="timeoutSeconds")
    """The maximum duration in seconds for the agent loop execution per invocation."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags to apply to the harness resource."""


class HarnessesRequestDict(TypedDict):
    harness_name: str
    client_token: NotRequired[str]
    execution_role_arn: str
    environment: NotRequired[HarnessEnvironmentProviderRequestDict]
    environment_artifact: NotRequired[HarnessEnvironmentArtifactDict]
    environment_variables: NotRequired[dict[str, str]]
    authorizer_configuration: NotRequired[AuthorizerConfigurationDict]
    model: NotRequired[HarnessModelConfigurationDict]
    system_prompt: NotRequired[list[HarnessSystemContentBlockDict]]
    tools: NotRequired[list[HarnessToolDict]]
    skills: NotRequired[list[HarnessSkillDict]]
    allowed_tools: NotRequired[list[str]]
    memory: NotRequired[HarnessMemoryConfigurationDict]
    truncation: NotRequired[HarnessTruncationConfigurationDict]
    hooks: NotRequired[list[HarnessHookDict]]
    max_iterations: NotRequired[int]
    max_tokens: NotRequired[int]
    timeout_seconds: NotRequired[int]
    tags: NotRequired[dict[str, str]]
