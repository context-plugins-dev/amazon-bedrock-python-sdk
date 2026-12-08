from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .web_search_result import WebSearchResult, WebSearchResultDict


class InvokeWebSearchOutput(SdkBaseModel):
    results: list[WebSearchResult]
    """The search results, in ranked order."""


class InvokeWebSearchOutputDict(TypedDict):
    results: list[WebSearchResultDict]
