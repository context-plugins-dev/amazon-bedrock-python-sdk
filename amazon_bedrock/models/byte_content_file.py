from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ByteContentFile(SdkBaseModel):
    media_type: str = Field(alias="mediaType")
    """The MIME type of data contained in the file used for chat."""

    data: str
    """The raw bytes of the file to attach. The maximum size of all files that is attached is 10MB. You can attach a
    maximum of 5 files."""


class ByteContentFileDict(TypedDict):
    media_type: str
    data: str
