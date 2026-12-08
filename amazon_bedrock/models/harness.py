from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .authorizer_configuration import AuthorizerConfiguration, AuthorizerConfigurationDict
from .enums.status_amazon_bedrock_harnesses_api import StatusAmazonBedrockHarnessesApiOrStr
from .harness_environment_artifact import HarnessEnvironmentArtifact, HarnessEnvironmentArtifactDict
from .harness_environment_provider import HarnessEnvironmentProvider, HarnessEnvironmentProviderDict
from .harness_hook import HarnessHook, HarnessHookDict
from .harness_memory_configuration import HarnessMemoryConfiguration, HarnessMemoryConfigurationDict
from .harness_model_configuration import HarnessModelConfiguration, HarnessModelConfigurationDict
from .harness_skill import HarnessSkill, HarnessSkillDict
from .harness_system_content_block import HarnessSystemContentBlock, HarnessSystemContentBlockDict
from .harness_tool import HarnessTool, HarnessToolDict
from .harness_truncation_configuration import HarnessTruncationConfiguration, HarnessTruncationConfigurationDict


class Harness(SdkBaseModel):
    harness_id: str = Field(alias="harnessId")
    """The ID of the harness."""

    harness_name: str = Field(alias="harnessName")
    """The name of the harness."""

    arn: str
    """The ARN of the harness."""

    status: StatusAmazonBedrockHarnessesApiOrStr
    """The status of the harness."""

    harness_version: Optional[str] = Field(default=UNSET, alias="harnessVersion")
    """The version of the harness. Incremented on every successful UpdateHarness."""

    execution_role_arn: str = Field(alias="executionRoleArn")
    """IAM role the harness assumes when running."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The createdAt time of the harness."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The updatedAt time of the harness."""

    model: HarnessModelConfiguration
    """Exactly one member is set."""

    system_prompt: list[HarnessSystemContentBlock] = Field(alias="systemPrompt")
    """The system prompt of the harness."""

    tools: list[HarnessTool]
    """The tools of the harness."""

    skills: list[HarnessSkill]
    """The skills of the harness."""

    allowed_tools: list[str] = Field(alias="allowedTools")
    """The allowed tools of the harness. All tools are allowed by default."""

    truncation: HarnessTruncationConfiguration
    environment: HarnessEnvironmentProvider
    """Exactly one member is set."""

    environment_artifact: Optional[HarnessEnvironmentArtifact] = Field(default=UNSET, alias="environmentArtifact")
    """Exactly one member is set."""

    environment_variables: Optional[dict[str, str]] = Field(default=UNSET, alias="environmentVariables")
    """Environment variables exposed in the environment in which the harness operates."""

    authorizer_configuration: Optional[AuthorizerConfiguration] = Field(default=UNSET, alias="authorizerConfiguration")
    """Exactly one member is set."""

    memory: Optional[HarnessMemoryConfiguration] = UNSET
    """Exactly one member is set."""

    hooks: Optional[list[HarnessHook]] = UNSET
    """The lifecycle hooks configured for the harness."""

    max_iterations: Optional[int] = Field(default=UNSET, alias="maxIterations")
    """The maximum number of iterations in the agent loop allowed before exiting per invocation."""

    max_tokens: Optional[int] = Field(default=UNSET, alias="maxTokens")
    """The maximum total number of output tokens the agent can generate across all model calls within a single
    invocation."""

    timeout_seconds: Optional[int] = Field(default=UNSET, alias="timeoutSeconds")
    """The maximum duration per invocation."""

    failure_reason: Optional[str] = Field(default=UNSET, alias="failureReason")
    """Reason why create or update operations fail."""


class HarnessDict(TypedDict):
    harness_id: str
    harness_name: str
    arn: str
    status: StatusAmazonBedrockHarnessesApiOrStr
    harness_version: NotRequired[str]
    execution_role_arn: str
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    model: HarnessModelConfigurationDict
    system_prompt: list[HarnessSystemContentBlockDict]
    tools: list[HarnessToolDict]
    skills: list[HarnessSkillDict]
    allowed_tools: list[str]
    truncation: HarnessTruncationConfigurationDict
    environment: HarnessEnvironmentProviderDict
    environment_artifact: NotRequired[HarnessEnvironmentArtifactDict]
    environment_variables: NotRequired[dict[str, str]]
    authorizer_configuration: NotRequired[AuthorizerConfigurationDict]
    memory: NotRequired[HarnessMemoryConfigurationDict]
    hooks: NotRequired[list[HarnessHookDict]]
    max_iterations: NotRequired[int]
    max_tokens: NotRequired[int]
    timeout_seconds: NotRequired[int]
    failure_reason: NotRequired[str]
