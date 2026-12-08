from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class WebSearchResult(SdkBaseModel):
    title: Optional[str] = UNSET
    """The title of the page."""

    url: Optional[str] = UNSET
    """The URL of the page."""

    text: str
    """A text extract from the page."""

    published_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="publishedAt")
    """The time the page was published. This field is absent when the publication time is not known."""


class WebSearchResultDict(TypedDict):
    title: NotRequired[str]
    url: NotRequired[str]
    text: str
    published_at: NotRequired[RFC3339DateTime]
