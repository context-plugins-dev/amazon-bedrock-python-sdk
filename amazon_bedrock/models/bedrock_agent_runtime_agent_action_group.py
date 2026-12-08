from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_runtime_action_group_executor import (
    BedrockAgentRuntimeActionGroupExecutor,
    BedrockAgentRuntimeActionGroupExecutorDict,
)
from .bedrock_agent_runtime_api_schema import BedrockAgentRuntimeApiSchema, BedrockAgentRuntimeApiSchemaDict
from .bedrock_agent_runtime_function_schema import (
    BedrockAgentRuntimeFunctionSchema,
    BedrockAgentRuntimeFunctionSchemaDict,
)
from .enums.parent_action_group_signature import ParentActionGroupSignatureOrStr


class BedrockAgentRuntimeAgentActionGroup(SdkBaseModel):
    action_group_name: str = Field(alias="actionGroupName")
    """The name of the action group."""

    description: Optional[str] = UNSET
    """A description of the action group."""

    parent_action_group_signature: Optional[ParentActionGroupSignatureOrStr] = Field(
        default=UNSET, alias="parentActionGroupSignature"
    )
    """Specify a built-in or computer use action for this action group. If you specify a value, you must leave the
    description, apiSchema, and actionGroupExecutor fields empty for this action group. To allow your agent to request
    the user for additional information when trying to complete a task, set this field to AMAZON.UserInput. To allow
    your agent to generate, run, and troubleshoot code when trying to complete a task, set this field to
    AMAZON.CodeInterpreter. To allow your agent to use an Anthropic computer use tool, specify one of the following
    values. Computer use is a new Anthropic Claude mode"""

    action_group_executor: Optional[BedrockAgentRuntimeActionGroupExecutor] = Field(
        default=UNSET, alias="actionGroupExecutor"
    )
    """Exactly one member is set."""

    api_schema: Optional[BedrockAgentRuntimeApiSchema] = Field(default=UNSET, alias="apiSchema")
    """Exactly one member is set."""

    function_schema: Optional[BedrockAgentRuntimeFunctionSchema] = Field(default=UNSET, alias="functionSchema")
    """Exactly one member is set."""

    parent_action_group_signature_params: Optional[dict[str, str]] = Field(
        default=UNSET, alias="parentActionGroupSignatureParams"
    )
    """The configuration settings for a computer use action. Computer use is a new Anthropic Claude model capability (in
    beta) available with Claude 3.7 Sonnet and Claude 3.5 Sonnet v2 only. For more information, see Configure an Amazon
    Bedrock Agent to complete tasks with computer use tools."""


class BedrockAgentRuntimeAgentActionGroupDict(TypedDict):
    action_group_name: str
    description: NotRequired[str]
    parent_action_group_signature: NotRequired[ParentActionGroupSignatureOrStr]
    action_group_executor: NotRequired[BedrockAgentRuntimeActionGroupExecutorDict]
    api_schema: NotRequired[BedrockAgentRuntimeApiSchemaDict]
    function_schema: NotRequired[BedrockAgentRuntimeFunctionSchemaDict]
    parent_action_group_signature_params: NotRequired[dict[str, str]]
