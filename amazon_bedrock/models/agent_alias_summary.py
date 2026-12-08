from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .agent_alias_routing_configuration_list_item import (
    AgentAliasRoutingConfigurationListItem,
    AgentAliasRoutingConfigurationListItemDict,
)
from .enums.agent_alias_status_variant_zxoumc import AgentAliasStatusVariantZxoumcOrStr
from .enums.alias_invocation_state import AliasInvocationStateOrStr


class AgentAliasSummary(SdkBaseModel):
    agent_alias_id: str = Field(alias="agentAliasId")
    """Contains details about"""

    agent_alias_name: str = Field(alias="agentAliasName")
    """The name of the alias."""

    description: Optional[str] = UNSET
    """The description of the alias."""

    routing_configuration: Optional[list[AgentAliasRoutingConfigurationListItem]] = Field(
        default=UNSET, alias="routingConfiguration"
    )
    """Contains details about the version of the agent with which the alias is associated."""

    agent_alias_status: AgentAliasStatusVariantZxoumcOrStr = Field(alias="agentAliasStatus")
    """The status of the alias."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The time at which the alias of the agent was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The time at which the alias was last updated."""

    alias_invocation_state: Optional[AliasInvocationStateOrStr] = Field(default=UNSET, alias="aliasInvocationState")
    """The invocation state for the agent alias. If the agent alias is running, the value is ACCEPT_INVOCATIONS. If the
    agent alias is paused, the value is REJECT_INVOCATIONS. Use the UpdateAgentAlias operation to change the invocation
    state."""


class AgentAliasSummaryDict(TypedDict):
    agent_alias_id: str
    agent_alias_name: str
    description: NotRequired[str]
    routing_configuration: NotRequired[list[AgentAliasRoutingConfigurationListItemDict]]
    agent_alias_status: AgentAliasStatusVariantZxoumcOrStr
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    alias_invocation_state: NotRequired[AliasInvocationStateOrStr]
