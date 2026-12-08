from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agent_summary import AgentSummary, AgentSummaryDict


class ListAgentsResponse(SdkBaseModel):
    agent_summaries: list[AgentSummary] = Field(alias="agentSummaries")
    """A list of objects, each of which contains information about an agent."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the total number of results is greater than the maxResults value provided in the request, use this token when
    making another request in the nextToken field to return the next batch of results."""


class ListAgentsResponseDict(TypedDict):
    agent_summaries: list[AgentSummaryDict]
    next_token: NotRequired[str]
