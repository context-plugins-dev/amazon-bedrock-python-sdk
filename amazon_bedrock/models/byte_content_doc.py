from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ByteContentDoc(SdkBaseModel):
    identifier: str
    """The file name of the document contained in the wrapper object."""

    content_type: str = Field(alias="contentType")
    """The MIME type of the document contained in the wrapper object."""

    data: str
    """The byte value of the file to upload, encoded as a Base-64 string."""


class ByteContentDocDict(TypedDict):
    identifier: str
    content_type: str
    data: str
