from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RetrievalResultGoogleDriveLocation(SdkBaseModel):
    url: Optional[str] = UNSET
    """The Google Drive URL for the data source location."""


class RetrievalResultGoogleDriveLocationDict(TypedDict):
    url: NotRequired[str]
