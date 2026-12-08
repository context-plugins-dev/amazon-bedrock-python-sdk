from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .harness_message import HarnessMessage, HarnessMessageDict
from .harness_model_configuration import HarnessModelConfiguration, HarnessModelConfigurationDict
from .harness_skill import HarnessSkill, HarnessSkillDict
from .harness_system_content_block import HarnessSystemContentBlock, HarnessSystemContentBlockDict
from .harness_tool import HarnessTool, HarnessToolDict


class HarnessesInvokeRequest(SdkBaseModel):
    messages: list[HarnessMessage]
    """The messages to send to the agent."""

    model: Optional[HarnessModelConfiguration] = UNSET
    """Exactly one member is set."""

    system_prompt: Optional[list[HarnessSystemContentBlock]] = Field(default=UNSET, alias="systemPrompt")
    """The system prompt to use for this invocation. If specified, overrides the harness default."""

    tools: Optional[list[HarnessTool]] = UNSET
    """The tools available to the agent for this invocation. If specified, overrides the harness default."""

    skills: Optional[list[HarnessSkill]] = UNSET
    """The skills available to the agent for this invocation. If specified, overrides the harness default."""

    allowed_tools: Optional[list[str]] = Field(default=UNSET, alias="allowedTools")
    """The tools that the agent is allowed to use for this invocation. If specified, overrides the harness default."""

    max_iterations: Optional[int] = Field(default=UNSET, alias="maxIterations")
    """The maximum number of iterations the agent loop can execute. If specified, overrides the harness default."""

    max_tokens: Optional[int] = Field(default=UNSET, alias="maxTokens")
    """The maximum number of tokens the agent can generate per iteration. If specified, overrides the harness
    default."""

    timeout_seconds: Optional[int] = Field(default=UNSET, alias="timeoutSeconds")
    """The maximum duration in seconds for the agent loop execution. If specified, overrides the harness default."""

    actor_id: Optional[str] = Field(default=UNSET, alias="actorId")
    """The actor ID for memory operations. Overrides the actor ID configured on the harness."""


class HarnessesInvokeRequestDict(TypedDict):
    messages: list[HarnessMessageDict]
    model: NotRequired[HarnessModelConfigurationDict]
    system_prompt: NotRequired[list[HarnessSystemContentBlockDict]]
    tools: NotRequired[list[HarnessToolDict]]
    skills: NotRequired[list[HarnessSkillDict]]
    allowed_tools: NotRequired[list[str]]
    max_iterations: NotRequired[int]
    max_tokens: NotRequired[int]
    timeout_seconds: NotRequired[int]
    actor_id: NotRequired[str]
