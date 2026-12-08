from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .browser_summary import BrowserSummary, BrowserSummaryDict


class ListBrowsersResponse(SdkBaseModel):
    browser_summaries: list[BrowserSummary] = Field(alias="browserSummaries")
    """The list of browser summaries."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to retrieve the next page of results."""


class ListBrowsersResponseDict(TypedDict):
    browser_summaries: list[BrowserSummaryDict]
    next_token: NotRequired[str]
