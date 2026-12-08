from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RetrievalResultWebLocation(SdkBaseModel):
    url: Optional[str] = UNSET
    """The web URL/URLs for the data source location."""


class RetrievalResultWebLocationDict(TypedDict):
    url: NotRequired[str]
