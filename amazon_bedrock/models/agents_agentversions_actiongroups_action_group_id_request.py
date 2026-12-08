from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action_group_executor import ActionGroupExecutor, ActionGroupExecutorDict
from .api_schema import ApiSchema, ApiSchemaDict
from .enums.action_group_state import ActionGroupStateOrStr
from .enums.parent_action_group_signature_agents_agentversions_actiongroups_action_group_id_request import (
    ParentActionGroupSignatureAgentsAgentversionsActiongroupsActionGroupIdRequestOrStr,
)
from .function_schema import FunctionSchema, FunctionSchemaDict


class AgentsAgentversionsActiongroupsActionGroupIdRequest(SdkBaseModel):
    action_group_name: str = Field(alias="actionGroupName")
    """Specifies a new name for the action group."""

    description: Optional[str] = UNSET
    """Specifies a new name for the action group."""

    parent_action_group_signature: Optional[
        ParentActionGroupSignatureAgentsAgentversionsActiongroupsActionGroupIdRequestOrStr
    ] = Field(default=UNSET, alias="parentActionGroupSignature")
    """Update the built-in or computer use action for this action group. If you specify a value, you must leave the
    description, apiSchema, and actionGroupExecutor fields empty for this action group. To allow your agent to request
    the user for additional information when trying to complete a task, set this field to AMAZON.UserInput. To allow
    your agent to generate, run, and troubleshoot code when trying to complete a task, set this field to
    AMAZON.CodeInterpreter. To allow your agent to use an Anthropic computer use tool, specify one of the following
    values. Computer use is a new Anthropic Claude mod"""

    parent_action_group_signature_params: Optional[dict[str, str]] = Field(
        default=UNSET, alias="parentActionGroupSignatureParams"
    )
    """The configuration settings for a computer use action. Computer use is a new Anthropic Claude model capability (in
    beta) available with Claude 3.7 Sonnet and Claude 3.5 Sonnet v2 only. For more information, see Configure an Amazon
    Bedrock Agent to complete tasks with computer use tools."""

    action_group_executor: Optional[ActionGroupExecutor] = Field(default=UNSET, alias="actionGroupExecutor")
    """Exactly one member is set."""

    action_group_state: Optional[ActionGroupStateOrStr] = Field(default=UNSET, alias="actionGroupState")
    """Specifies whether the action group is available for the agent to invoke or not when sending an InvokeAgent
    request."""

    api_schema: Optional[ApiSchema] = Field(default=UNSET, alias="apiSchema")
    """Exactly one member is set."""

    function_schema: Optional[FunctionSchema] = Field(default=UNSET, alias="functionSchema")
    """Exactly one member is set."""


class AgentsAgentversionsActiongroupsActionGroupIdRequestDict(TypedDict):
    action_group_name: str
    description: NotRequired[str]
    parent_action_group_signature: NotRequired[
        ParentActionGroupSignatureAgentsAgentversionsActiongroupsActionGroupIdRequestOrStr
    ]
    parent_action_group_signature_params: NotRequired[dict[str, str]]
    action_group_executor: NotRequired[ActionGroupExecutorDict]
    action_group_state: NotRequired[ActionGroupStateOrStr]
    api_schema: NotRequired[ApiSchemaDict]
    function_schema: NotRequired[FunctionSchemaDict]
