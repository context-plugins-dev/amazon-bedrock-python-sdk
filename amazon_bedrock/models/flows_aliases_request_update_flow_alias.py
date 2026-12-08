from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .flow_alias_concurrency_configuration import (
    FlowAliasConcurrencyConfiguration,
    FlowAliasConcurrencyConfigurationDict,
)
from .flow_alias_routing_configuration_list_item import (
    FlowAliasRoutingConfigurationListItem,
    FlowAliasRoutingConfigurationListItemDict,
)


class FlowsAliasesRequestUpdateFlowAlias(SdkBaseModel):
    name: str
    """The name of the alias."""

    description: Optional[str] = UNSET
    """A description for the alias."""

    routing_configuration: list[FlowAliasRoutingConfigurationListItem] = Field(alias="routingConfiguration")
    """Contains information about the version to which to map the alias."""

    concurrency_configuration: Optional[FlowAliasConcurrencyConfiguration] = Field(
        default=UNSET, alias="concurrencyConfiguration"
    )


class FlowsAliasesRequestUpdateFlowAliasDict(TypedDict):
    name: str
    description: NotRequired[str]
    routing_configuration: list[FlowAliasRoutingConfigurationListItemDict]
    concurrency_configuration: NotRequired[FlowAliasConcurrencyConfigurationDict]
