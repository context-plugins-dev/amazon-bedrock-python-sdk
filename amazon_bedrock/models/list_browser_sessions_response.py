from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .browser_session_summary import BrowserSessionSummary, BrowserSessionSummaryDict


class ListBrowserSessionsResponse(SdkBaseModel):
    items: list[BrowserSessionSummary]
    """The list of browser sessions that match the specified criteria."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use in a subsequent ListBrowserSessions request to get the next set of results."""


class ListBrowserSessionsResponseDict(TypedDict):
    items: list[BrowserSessionSummaryDict]
    next_token: NotRequired[str]
