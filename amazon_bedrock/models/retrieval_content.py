from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RetrievalContent(SdkBaseModel):
    byte_content: Optional[str] = Field(default=UNSET, alias="byteContent")
    """The binary content of the retrieved item."""

    text: Optional[str] = UNSET
    """The text content of the retrieved item."""

    mime_type: str = Field(alias="mimeType")
    """The MIME type of the retrieved content."""


class RetrievalContentDict(TypedDict):
    byte_content: NotRequired[str]
    text: NotRequired[str]
    mime_type: str
