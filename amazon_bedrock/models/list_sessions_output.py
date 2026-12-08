from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agentcore_session_summary import BedrockAgentcoreSessionSummary, BedrockAgentcoreSessionSummaryDict


class ListSessionsOutput(SdkBaseModel):
    session_summaries: list[BedrockAgentcoreSessionSummary] = Field(alias="sessionSummaries")
    """The list of session summaries that match the specified criteria."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use in a subsequent request to get the next set of results. This value is null when there are no
    more results to return."""


class ListSessionsOutputDict(TypedDict):
    session_summaries: list[BedrockAgentcoreSessionSummaryDict]
    next_token: NotRequired[str]
