from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agent_runtime_version_summary import AgentRuntimeVersionSummary, AgentRuntimeVersionSummaryDict


class ListAgentRuntimeVersionsByCapacityProviderOutput(SdkBaseModel):
    agent_runtimes: list[AgentRuntimeVersionSummary] = Field(alias="agentRuntimes")
    """The list of agent runtime versions that are associated with the capacity provider."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the total number of results is greater than the maxResults value provided in the request, use this token when
    making another request in the nextToken field to return the next batch of results."""


class ListAgentRuntimeVersionsByCapacityProviderOutputDict(TypedDict):
    agent_runtimes: list[AgentRuntimeVersionSummaryDict]
    next_token: NotRequired[str]
