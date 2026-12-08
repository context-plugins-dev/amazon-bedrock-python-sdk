from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agent_alias_summary import AgentAliasSummary, AgentAliasSummaryDict


class ListAgentAliasesResponse(SdkBaseModel):
    agent_alias_summaries: list[AgentAliasSummary] = Field(alias="agentAliasSummaries")
    """A list of objects, each of which contains information about an alias of the agent."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the total number of results is greater than the maxResults value provided in the request, use this token when
    making another request in the nextToken field to return the next batch of results."""


class ListAgentAliasesResponseDict(TypedDict):
    agent_alias_summaries: list[AgentAliasSummaryDict]
    next_token: NotRequired[str]
