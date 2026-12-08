from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SearchResultContentBlock(SdkBaseModel):
    text: str
    """The actual text content"""


class SearchResultContentBlockDict(TypedDict):
    text: str
