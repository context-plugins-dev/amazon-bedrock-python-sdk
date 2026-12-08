from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .web_search_filters import WebSearchFilters, WebSearchFiltersDict


class WebSearchInvokeRequest(SdkBaseModel):
    search_query: str = Field(alias="searchQuery")
    """The text to search for."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return. Defaults to 25."""

    filters: Optional[WebSearchFilters] = UNSET


class WebSearchInvokeRequestDict(TypedDict):
    search_query: str
    max_results: NotRequired[int]
    filters: NotRequired[WebSearchFiltersDict]
