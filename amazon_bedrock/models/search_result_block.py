from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .citations_config import CitationsConfig, CitationsConfigDict
from .search_result_content_block import SearchResultContentBlock, SearchResultContentBlockDict


class SearchResultBlock(SdkBaseModel):
    source: str
    """The source URL or identifier for the content."""

    title: str
    """A descriptive title for the search result."""

    content: list[SearchResultContentBlock]
    """An array of search result content block."""

    citations: Optional[CitationsConfig] = UNSET


class SearchResultBlockDict(TypedDict):
    source: str
    title: str
    content: list[SearchResultContentBlockDict]
    citations: NotRequired[CitationsConfigDict]
