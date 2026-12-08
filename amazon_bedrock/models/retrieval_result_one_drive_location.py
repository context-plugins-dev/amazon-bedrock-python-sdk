from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RetrievalResultOneDriveLocation(SdkBaseModel):
    url: Optional[str] = UNSET
    """The OneDrive URL for the data source location."""


class RetrievalResultOneDriveLocationDict(TypedDict):
    url: NotRequired[str]
