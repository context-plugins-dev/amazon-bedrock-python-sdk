from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SearchResultLocation(SdkBaseModel):
    search_result_index: Optional[int] = Field(default=UNSET, alias="searchResultIndex")
    """The index of the search result content block where the cited content is found."""

    start: Optional[int] = UNSET
    """The starting position in the content array where the cited content begins."""

    end: Optional[int] = UNSET
    """The ending position in the content array where the cited content ends."""


class SearchResultLocationDict(TypedDict):
    search_result_index: NotRequired[int]
    start: NotRequired[int]
    end: NotRequired[int]
