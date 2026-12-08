from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .harness_environment_provider_request import (
    HarnessEnvironmentProviderRequest,
    HarnessEnvironmentProviderRequestDict,
)
from .harness_hook import HarnessHook, HarnessHookDict
from .harness_model_configuration import HarnessModelConfiguration, HarnessModelConfigurationDict
from .harness_skill import HarnessSkill, HarnessSkillDict
from .harness_system_content_block import HarnessSystemContentBlock, HarnessSystemContentBlockDict
from .harness_tool import HarnessTool, HarnessToolDict
from .harness_truncation_configuration import HarnessTruncationConfiguration, HarnessTruncationConfigurationDict
from .updated_authorizer_configuration import UpdatedAuthorizerConfiguration, UpdatedAuthorizerConfigurationDict
from .updated_harness_environment_artifact import (
    UpdatedHarnessEnvironmentArtifact,
    UpdatedHarnessEnvironmentArtifactDict,
)
from .updated_harness_memory_configuration import (
    UpdatedHarnessMemoryConfiguration,
    UpdatedHarnessMemoryConfigurationDict,
)


class HarnessesRequestUpdateHarness(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure idempotency of the request."""

    execution_role_arn: Optional[str] = Field(default=UNSET, alias="executionRoleArn")
    """The ARN of the IAM role that the harness assumes when running. If not specified, the existing value is
    retained."""

    environment: Optional[HarnessEnvironmentProviderRequest] = UNSET
    """Exactly one member is set."""

    environment_artifact: Optional[UpdatedHarnessEnvironmentArtifact] = Field(
        default=UNSET, alias="environmentArtifact"
    )
    environment_variables: Optional[dict[str, str]] = Field(default=UNSET, alias="environmentVariables")
    """Environment variables to set in the harness runtime environment. If specified, this replaces all existing
    environment variables. If not specified, the existing value is retained."""

    authorizer_configuration: Optional[UpdatedAuthorizerConfiguration] = Field(
        default=UNSET, alias="authorizerConfiguration"
    )
    model: Optional[HarnessModelConfiguration] = UNSET
    """Exactly one member is set."""

    system_prompt: Optional[list[HarnessSystemContentBlock]] = Field(default=UNSET, alias="systemPrompt")
    """The system prompt that defines the agent's behavior. If not specified, the existing value is retained."""

    tools: Optional[list[HarnessTool]] = UNSET
    """The tools available to the agent. If specified, this replaces all existing tools. If not specified, the existing
    value is retained."""

    skills: Optional[list[HarnessSkill]] = UNSET
    """The skills available to the agent. If specified, this replaces all existing skills. If not specified, the
    existing value is retained."""

    allowed_tools: Optional[list[str]] = Field(default=UNSET, alias="allowedTools")
    """The tools that the agent is allowed to use. If specified, this replaces all existing allowed tools. If not
    specified, the existing value is retained."""

    memory: Optional[UpdatedHarnessMemoryConfiguration] = UNSET
    truncation: Optional[HarnessTruncationConfiguration] = UNSET
    hooks: Optional[list[HarnessHook]] = UNSET
    """The lifecycle hooks to run at defined points in the agent loop. If specified, this replaces all existing hooks.
    If not specified, the existing hooks are retained."""

    max_iterations: Optional[int] = Field(default=UNSET, alias="maxIterations")
    """The maximum number of iterations the agent loop can execute per invocation. If not specified, the existing value
    is retained."""

    max_tokens: Optional[int] = Field(default=UNSET, alias="maxTokens")
    """The maximum total number of output tokens the agent can generate across all model calls within a single
    invocation. If not specified, the existing value is retained."""

    timeout_seconds: Optional[int] = Field(default=UNSET, alias="timeoutSeconds")
    """The maximum duration in seconds for the agent loop execution per invocation. If not specified, the existing value
    is retained."""


class HarnessesRequestUpdateHarnessDict(TypedDict):
    client_token: NotRequired[str]
    execution_role_arn: NotRequired[str]
    environment: NotRequired[HarnessEnvironmentProviderRequestDict]
    environment_artifact: NotRequired[UpdatedHarnessEnvironmentArtifactDict]
    environment_variables: NotRequired[dict[str, str]]
    authorizer_configuration: NotRequired[UpdatedAuthorizerConfigurationDict]
    model: NotRequired[HarnessModelConfigurationDict]
    system_prompt: NotRequired[list[HarnessSystemContentBlockDict]]
    tools: NotRequired[list[HarnessToolDict]]
    skills: NotRequired[list[HarnessSkillDict]]
    allowed_tools: NotRequired[list[str]]
    memory: NotRequired[UpdatedHarnessMemoryConfigurationDict]
    truncation: NotRequired[HarnessTruncationConfigurationDict]
    hooks: NotRequired[list[HarnessHookDict]]
    max_iterations: NotRequired[int]
    max_tokens: NotRequired[int]
    timeout_seconds: NotRequired[int]
