from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DocumentChunkLocation(SdkBaseModel):
    document_index: Optional[int] = Field(default=UNSET, alias="documentIndex")
    """The index of the document within the array of documents provided in the request."""

    start: Optional[int] = UNSET
    """The starting chunk identifier or index of the cited content within the document."""

    end: Optional[int] = UNSET
    """The ending chunk identifier or index of the cited content within the document."""


class DocumentChunkLocationDict(TypedDict):
    document_index: NotRequired[int]
    start: NotRequired[int]
    end: NotRequired[int]
