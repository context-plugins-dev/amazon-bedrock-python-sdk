from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .browser_profile_summary import BrowserProfileSummary, BrowserProfileSummaryDict


class ListBrowserProfilesResponse(SdkBaseModel):
    profile_summaries: list[BrowserProfileSummary] = Field(alias="profileSummaries")
    """The list of browser profile summaries."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to retrieve the next page of results."""


class ListBrowserProfilesResponseDict(TypedDict):
    profile_summaries: list[BrowserProfileSummaryDict]
    next_token: NotRequired[str]
