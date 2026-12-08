from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .flow_alias_concurrency_configuration import (
    FlowAliasConcurrencyConfiguration,
    FlowAliasConcurrencyConfigurationDict,
)
from .flow_alias_routing_configuration_list_item import (
    FlowAliasRoutingConfigurationListItem,
    FlowAliasRoutingConfigurationListItemDict,
)


class FlowAliasSummary(SdkBaseModel):
    name: str
    """The name of the alias."""

    description: Optional[str] = UNSET
    """A description of the alias."""

    routing_configuration: list[FlowAliasRoutingConfigurationListItem] = Field(alias="routingConfiguration")
    """A list of configurations about the versions that the alias maps to. Currently, you can only specify one."""

    concurrency_configuration: Optional[FlowAliasConcurrencyConfiguration] = Field(
        default=UNSET, alias="concurrencyConfiguration"
    )
    flow_id: str = Field(alias="flowId")
    """The unique identifier of the flow."""

    id: str
    """The unique identifier of the alias of the flow."""

    arn: str
    """The Amazon Resource Name (ARN) of the alias."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The time at which the alias was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The time at which the alias was last updated."""


class FlowAliasSummaryDict(TypedDict):
    name: str
    description: NotRequired[str]
    routing_configuration: list[FlowAliasRoutingConfigurationListItemDict]
    concurrency_configuration: NotRequired[FlowAliasConcurrencyConfigurationDict]
    flow_id: str
    id: str
    arn: str
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
