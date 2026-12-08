from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .agent_alias_routing_configuration_list_item import (
    AgentAliasRoutingConfigurationListItem,
    AgentAliasRoutingConfigurationListItemDict,
)


class AgentAliasHistoryEvent(SdkBaseModel):
    routing_configuration: Optional[list[AgentAliasRoutingConfigurationListItem]] = Field(
        default=UNSET, alias="routingConfiguration"
    )
    """Contains details about the version of the agent with which the alias is associated."""

    end_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endDate")
    """The date that the alias stopped being associated to the version in the routingConfiguration object"""

    start_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startDate")
    """The date that the alias began being associated to the version in the routingConfiguration object."""


class AgentAliasHistoryEventDict(TypedDict):
    routing_configuration: NotRequired[list[AgentAliasRoutingConfigurationListItemDict]]
    end_date: NotRequired[RFC3339DateTime]
    start_date: NotRequired[RFC3339DateTime]
