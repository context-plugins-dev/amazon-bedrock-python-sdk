from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetDocumentContentResponse(SdkBaseModel):
    mime_type: str = Field(alias="mimeType")
    """The MIME type of the returned content. For RAW format, this is the original file type (for example,
    application/pdf), or the image type (for example, image/png) if you specify mediaId. For EXTRACTED format, this is
    always application/json."""

    presigned_url: str = Field(alias="presignedUrl")
    """A pre-signed URL for downloading the document content, or the selected image if you specify mediaId. The URL
    expires after 5 minutes."""

    document_content_length: Optional[int] = Field(default=UNSET, alias="documentContentLength")
    """The size, in bytes, of the content available at the pre-signed URL."""


class GetDocumentContentResponseDict(TypedDict):
    mime_type: str
    presigned_url: str
    document_content_length: NotRequired[int]
