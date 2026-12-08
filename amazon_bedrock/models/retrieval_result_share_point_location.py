from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RetrievalResultSharePointLocation(SdkBaseModel):
    url: Optional[str] = UNSET
    """The SharePoint site URL for the data source location."""


class RetrievalResultSharePointLocationDict(TypedDict):
    url: NotRequired[str]
