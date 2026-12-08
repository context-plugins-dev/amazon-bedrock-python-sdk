from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agent_knowledge_base_summary import AgentKnowledgeBaseSummary, AgentKnowledgeBaseSummaryDict


class ListAgentKnowledgeBasesResponse(SdkBaseModel):
    agent_knowledge_base_summaries: list[AgentKnowledgeBaseSummary] = Field(alias="agentKnowledgeBaseSummaries")
    """A list of objects, each of which contains information about a knowledge base associated with the agent."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the total number of results is greater than the maxResults value provided in the request, use this token when
    making another request in the nextToken field to return the next batch of results."""


class ListAgentKnowledgeBasesResponseDict(TypedDict):
    agent_knowledge_base_summaries: list[AgentKnowledgeBaseSummaryDict]
    next_token: NotRequired[str]
