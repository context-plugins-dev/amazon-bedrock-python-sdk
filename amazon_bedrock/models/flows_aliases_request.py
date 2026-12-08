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


class FlowsAliasesRequest(SdkBaseModel):
    name: str
    """A name for the alias."""

    description: Optional[str] = UNSET
    """A description for the alias."""

    routing_configuration: list[FlowAliasRoutingConfigurationListItem] = Field(alias="routingConfiguration")
    """Contains information about the version to which to map the alias."""

    concurrency_configuration: Optional[FlowAliasConcurrencyConfiguration] = Field(
        default=UNSET, alias="concurrencyConfiguration"
    )
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token
    matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information,
    see Ensuring idempotency."""

    tags: Optional[dict[str, str]] = UNSET
    """Any tags that you want to attach to the alias of the flow. For more information, see Tagging resources in Amazon
    Bedrock."""


class FlowsAliasesRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    routing_configuration: list[FlowAliasRoutingConfigurationListItemDict]
    concurrency_configuration: NotRequired[FlowAliasConcurrencyConfigurationDict]
    client_token: NotRequired[str]
    tags: NotRequired[dict[str, str]]
