from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.document_content_type_amazon_bedrock_operations_api import (
    DocumentContentTypeAmazonBedrockOperationsApiOrStr,
)


class AutomatedReasoningPolicySourceDocument(SdkBaseModel):
    document: str
    """The raw content of the source document as a binary blob."""

    document_content_type: DocumentContentTypeAmazonBedrockOperationsApiOrStr = Field(alias="documentContentType")
    """The MIME type of the document (e.g., application/pdf, text/plain)."""

    document_name: str = Field(alias="documentName")
    """The name of the source document for identification purposes."""

    document_description: Optional[str] = Field(default=UNSET, alias="documentDescription")
    """An optional description providing context about the document's content and purpose."""

    document_hash: str = Field(alias="documentHash")
    """A SHA-256 hash of the document content, used for verification and integrity checking."""


class AutomatedReasoningPolicySourceDocumentDict(TypedDict):
    document: str
    document_content_type: DocumentContentTypeAmazonBedrockOperationsApiOrStr
    document_name: str
    document_description: NotRequired[str]
    document_hash: str
