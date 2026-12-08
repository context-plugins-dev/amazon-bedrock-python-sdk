from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .document_content_block import DocumentContentBlock, DocumentContentBlockDict
from .s3_location import S3Location, S3LocationDict


class DocumentSource(SdkBaseModel):
    """Exactly one member is set."""

    bytes_: Optional[str] = Field(default=UNSET, alias="bytes")
    """The raw bytes for the document. If you use an Amazon Web Services SDK, you don't need to encode the bytes in
    base64."""

    s3_location: Optional[S3Location] = Field(default=UNSET, alias="s3Location")
    text: Optional[str] = UNSET
    """The text content of the document source."""

    content: Optional[list[DocumentContentBlock]] = UNSET
    """The structured content of the document source, which may include various content blocks such as text, images, or
    other document elements."""


class DocumentSourceDict(TypedDict):
    bytes_: NotRequired[str]
    s3_location: NotRequired[S3LocationDict]
    text: NotRequired[str]
    content: NotRequired[list[DocumentContentBlockDict]]
