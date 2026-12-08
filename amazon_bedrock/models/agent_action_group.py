from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .action_group_executor import ActionGroupExecutor, ActionGroupExecutorDict
from .api_schema import ApiSchema, ApiSchemaDict
from .enums.action_group_state import ActionGroupStateOrStr
from .enums.parent_action_signature import ParentActionSignatureOrStr
from .function_schema import FunctionSchema, FunctionSchemaDict


class AgentActionGroup(SdkBaseModel):
    agent_id: str = Field(alias="agentId")
    """The unique identifier of the agent to which the action group belongs."""

    agent_version: str = Field(alias="agentVersion")
    """The version of the agent to which the action group belongs."""

    action_group_id: str = Field(alias="actionGroupId")
    """The unique identifier of the action group."""

    action_group_name: str = Field(alias="actionGroupName")
    """The name of the action group."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token
    matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information,
    see Ensuring idempotency."""

    description: Optional[str] = UNSET
    """The description of the action group."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The time at which the action group was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The time at which the action group was last updated."""

    parent_action_signature: Optional[ParentActionSignatureOrStr] = Field(default=UNSET, alias="parentActionSignature")
    """If this field is set as AMAZON.UserInput, the agent can request the user for additional information when trying
    to complete a task. The description, apiSchema, and actionGroupExecutor fields must be blank for this action group.
    During orchestration, if the agent determines that it needs to invoke an API in an action group, but doesn't have
    enough information to complete the API request, it will invoke this action group instead and return an Observation
    reprompting the user for more information."""

    parent_action_group_signature_params: Optional[dict[str, str]] = Field(
        default=UNSET, alias="parentActionGroupSignatureParams"
    )
    """The configuration settings for a computer use action. Computer use is a new Anthropic Claude model capability (in
    beta) available with Claude 3.7 Sonnet and Claude 3.5 Sonnet v2 only. For more information, see Configure an Amazon
    Bedrock Agent to complete tasks with computer use tools."""

    action_group_executor: Optional[ActionGroupExecutor] = Field(default=UNSET, alias="actionGroupExecutor")
    """Exactly one member is set."""

    api_schema: Optional[ApiSchema] = Field(default=UNSET, alias="apiSchema")
    """Exactly one member is set."""

    function_schema: Optional[FunctionSchema] = Field(default=UNSET, alias="functionSchema")
    """Exactly one member is set."""

    action_group_state: ActionGroupStateOrStr = Field(alias="actionGroupState")
    """Specifies whether the action group is available for the agent to invoke or not when sending an InvokeAgent
    request."""


class AgentActionGroupDict(TypedDict):
    agent_id: str
    agent_version: str
    action_group_id: str
    action_group_name: str
    client_token: NotRequired[str]
    description: NotRequired[str]
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    parent_action_signature: NotRequired[ParentActionSignatureOrStr]
    parent_action_group_signature_params: NotRequired[dict[str, str]]
    action_group_executor: NotRequired[ActionGroupExecutorDict]
    api_schema: NotRequired[ApiSchemaDict]
    function_schema: NotRequired[FunctionSchemaDict]
    action_group_state: ActionGroupStateOrStr
