from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agent_alias_routing_configuration_list_item import (
    AgentAliasRoutingConfigurationListItem,
    AgentAliasRoutingConfigurationListItemDict,
)


class AgentsAgentaliasesRequest(SdkBaseModel):
    agent_alias_name: str = Field(alias="agentAliasName")
    """The name of the alias."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token
    matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information,
    see Ensuring idempotency."""

    description: Optional[str] = UNSET
    """A description of the alias of the agent."""

    routing_configuration: Optional[list[AgentAliasRoutingConfigurationListItem]] = Field(
        default=UNSET, alias="routingConfiguration"
    )
    """Contains details about the routing configuration of the alias."""

    tags: Optional[dict[str, str]] = UNSET
    """Any tags that you want to attach to the alias of the agent."""


class AgentsAgentaliasesRequestDict(TypedDict):
    agent_alias_name: str
    client_token: NotRequired[str]
    description: NotRequired[str]
    routing_configuration: NotRequired[list[AgentAliasRoutingConfigurationListItemDict]]
    tags: NotRequired[dict[str, str]]
