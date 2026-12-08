from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agent_version_summary import AgentVersionSummary, AgentVersionSummaryDict


class ListAgentVersionsResponse(SdkBaseModel):
    agent_version_summaries: list[AgentVersionSummary] = Field(alias="agentVersionSummaries")
    """A list of objects, each of which contains information about a version of the agent."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the total number of results is greater than the maxResults value provided in the request, use this token when
    making another request in the nextToken field to return the next batch of results."""


class ListAgentVersionsResponseDict(TypedDict):
    agent_version_summaries: list[AgentVersionSummaryDict]
    next_token: NotRequired[str]
