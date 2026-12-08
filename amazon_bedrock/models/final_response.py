from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .metadata import Metadata, MetadataDict


class FinalResponse(SdkBaseModel):
    text: Optional[str] = UNSET
    """The text in the response to the user."""

    metadata: Optional[Metadata] = UNSET


class FinalResponseDict(TypedDict):
    text: NotRequired[str]
    metadata: NotRequired[MetadataDict]
