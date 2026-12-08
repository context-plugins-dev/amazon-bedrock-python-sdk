from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .agent_alias_history_event import AgentAliasHistoryEvent, AgentAliasHistoryEventDict
from .agent_alias_routing_configuration_list_item import (
    AgentAliasRoutingConfigurationListItem,
    AgentAliasRoutingConfigurationListItemDict,
)
from .enums.agent_alias_status import AgentAliasStatusOrStr
from .enums.alias_invocation_state import AliasInvocationStateOrStr


class AgentAlias(SdkBaseModel):
    agent_id: str = Field(alias="agentId")
    """The unique identifier of the agent."""

    agent_alias_id: str = Field(alias="agentAliasId")
    """The unique identifier of the alias of the agent."""

    agent_alias_name: str = Field(alias="agentAliasName")
    """The name of the alias of the agent."""

    agent_alias_arn: str = Field(alias="agentAliasArn")
    """The Amazon Resource Name (ARN) of the alias of the agent."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token
    matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information,
    see Ensuring idempotency."""

    description: Optional[str] = UNSET
    """The description of the alias of the agent."""

    routing_configuration: list[AgentAliasRoutingConfigurationListItem] = Field(alias="routingConfiguration")
    """Contains details about the routing configuration of the alias."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The time at which the alias of the agent was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The time at which the alias was last updated."""

    agent_alias_history_events: Optional[list[AgentAliasHistoryEvent]] = Field(
        default=UNSET, alias="agentAliasHistoryEvents"
    )
    """Contains details about the history of the alias."""

    agent_alias_status: AgentAliasStatusOrStr = Field(alias="agentAliasStatus")
    """The status of the alias of the agent and whether it is ready for use. The following statuses are possible:
    CREATING – The agent alias is being created. PREPARED – The agent alias is finished being created or updated and is
    ready to be invoked. FAILED – The agent alias API operation failed. UPDATING – The agent alias is being updated.
    DELETING – The agent alias is being deleted. DISSOCIATED - The agent alias has no version associated with it."""

    failure_reasons: Optional[list[str]] = Field(default=UNSET, alias="failureReasons")
    """Information on the failure of Provisioned Throughput assigned to an agent alias."""

    alias_invocation_state: Optional[AliasInvocationStateOrStr] = Field(default=UNSET, alias="aliasInvocationState")
    """The invocation state for the agent alias. If the agent alias is running, the value is ACCEPT_INVOCATIONS. If the
    agent alias is paused, the value is REJECT_INVOCATIONS. Use the UpdateAgentAlias operation to change the invocation
    state."""


class AgentAliasDict(TypedDict):
    agent_id: str
    agent_alias_id: str
    agent_alias_name: str
    agent_alias_arn: str
    client_token: NotRequired[str]
    description: NotRequired[str]
    routing_configuration: list[AgentAliasRoutingConfigurationListItemDict]
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    agent_alias_history_events: NotRequired[list[AgentAliasHistoryEventDict]]
    agent_alias_status: AgentAliasStatusOrStr
    failure_reasons: NotRequired[list[str]]
    alias_invocation_state: NotRequired[AliasInvocationStateOrStr]
