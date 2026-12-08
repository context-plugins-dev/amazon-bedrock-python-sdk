from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .document_content import DocumentContent, DocumentContentDict
from .document_metadata import DocumentMetadata, DocumentMetadataDict


class KnowledgeBaseDocument(SdkBaseModel):
    metadata: Optional[DocumentMetadata] = UNSET
    content: DocumentContent


class KnowledgeBaseDocumentDict(TypedDict):
    metadata: NotRequired[DocumentMetadataDict]
    content: DocumentContentDict
