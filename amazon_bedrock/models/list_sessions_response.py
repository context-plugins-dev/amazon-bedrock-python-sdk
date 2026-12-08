from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .session_summary import SessionSummary, SessionSummaryDict


class ListSessionsResponse(SdkBaseModel):
    session_summaries: list[SessionSummary] = Field(alias="sessionSummaries")
    """A list of summaries for each session in your Amazon Web Services account."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the total number of results is greater than the maxResults value provided in the request, use this token when
    making another request in the nextToken field to return the next batch of results."""


class ListSessionsResponseDict(TypedDict):
    session_summaries: list[SessionSummaryDict]
    next_token: NotRequired[str]
