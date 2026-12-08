from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AgentAliasRoutingConfigurationListItem(SdkBaseModel):
    agent_version: Optional[str] = Field(default=UNSET, alias="agentVersion")
    """The version of the agent with which the alias is associated."""

    provisioned_throughput: Optional[str] = Field(default=UNSET, alias="provisionedThroughput")
    """Information on the Provisioned Throughput assigned to an agent alias."""


class AgentAliasRoutingConfigurationListItemDict(TypedDict):
    agent_version: NotRequired[str]
    provisioned_throughput: NotRequired[str]
