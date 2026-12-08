from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agent_alias_routing_configuration_list_item import (
    AgentAliasRoutingConfigurationListItem,
    AgentAliasRoutingConfigurationListItemDict,
)
from .enums.alias_invocation_state_agents_agentaliases_request import AliasInvocationStateAgentsAgentaliasesRequestOrStr


class AgentsAgentaliasesRequestUpdateAgentAlias(SdkBaseModel):
    agent_alias_name: str = Field(alias="agentAliasName")
    """Specifies a new name for the alias."""

    description: Optional[str] = UNSET
    """Specifies a new description for the alias."""

    routing_configuration: Optional[list[AgentAliasRoutingConfigurationListItem]] = Field(
        default=UNSET, alias="routingConfiguration"
    )
    """Contains details about the routing configuration of the alias."""

    alias_invocation_state: Optional[AliasInvocationStateAgentsAgentaliasesRequestOrStr] = Field(
        default=UNSET, alias="aliasInvocationState"
    )
    """The invocation state for the agent alias. To pause the agent alias, set the value to REJECT_INVOCATIONS. To start
    the agent alias running again, set the value to ACCEPT_INVOCATIONS. Use the GetAgentAlias, or ListAgentAliases,
    operation to get the invocation state of an agent alias."""


class AgentsAgentaliasesRequestUpdateAgentAliasDict(TypedDict):
    agent_alias_name: str
    description: NotRequired[str]
    routing_configuration: NotRequired[list[AgentAliasRoutingConfigurationListItemDict]]
    alias_invocation_state: NotRequired[AliasInvocationStateAgentsAgentaliasesRequestOrStr]
