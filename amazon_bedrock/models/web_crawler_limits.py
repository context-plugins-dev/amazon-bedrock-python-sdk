from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WebCrawlerLimits(SdkBaseModel):
    rate_limit: Optional[int] = Field(default=UNSET, alias="rateLimit")
    """The max rate at which pages are crawled, up to 300 per minute per host."""

    max_pages: Optional[int] = Field(default=UNSET, alias="maxPages")
    """The max number of web pages crawled from your source URLs, up to 25,000 pages. If the web pages exceed this
    limit, the data source sync will fail and no web pages will be ingested."""


class WebCrawlerLimitsDict(TypedDict):
    rate_limit: NotRequired[int]
    max_pages: NotRequired[int]
