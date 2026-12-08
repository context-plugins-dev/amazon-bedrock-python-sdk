from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BedrockAgentByteContentDoc(SdkBaseModel):
    mime_type: str = Field(alias="mimeType")
    """The MIME type of the content. For a list of MIME types, see Media Types. The following MIME types are supported:
    text/plain text/html text/csv text/vtt message/rfc822 application/xhtml+xml application/pdf application/msword
    application/vnd.ms-word.document.macroenabled.12 application/vnd.ms-word.template.macroenabled.12
    application/vnd.ms-excel application/vnd.ms-excel.addin.macroenabled.12
    application/vnd.ms-excel.sheet.macroenabled.12 application/vnd.ms-excel.template.macroenabled.12
    application/vnd.ms-excel.sheet.binary.macroenabled.12 application/vnd.ms-spreadsheetml application/vnd.openxm"""

    data: str
    """The base64-encoded string of the content."""


class BedrockAgentByteContentDocDict(TypedDict):
    mime_type: str
    data: str
