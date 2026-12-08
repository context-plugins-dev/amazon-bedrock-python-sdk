from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agent_collaborator_summary import AgentCollaboratorSummary, AgentCollaboratorSummaryDict


class ListAgentCollaboratorsResponse(SdkBaseModel):
    agent_collaborator_summaries: list[AgentCollaboratorSummary] = Field(alias="agentCollaboratorSummaries")
    """A list of collaborator summaries."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Specify the pagination token from a previous request to retrieve the next page of results."""


class ListAgentCollaboratorsResponseDict(TypedDict):
    agent_collaborator_summaries: list[AgentCollaboratorSummaryDict]
    next_token: NotRequired[str]
