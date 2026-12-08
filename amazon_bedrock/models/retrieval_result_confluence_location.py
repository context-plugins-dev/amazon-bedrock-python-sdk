from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RetrievalResultConfluenceLocation(SdkBaseModel):
    url: Optional[str] = UNSET
    """The Confluence host URL for the data source location."""


class RetrievalResultConfluenceLocationDict(TypedDict):
    url: NotRequired[str]
