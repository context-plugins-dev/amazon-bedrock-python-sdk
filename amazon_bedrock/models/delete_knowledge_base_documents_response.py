from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .knowledge_base_document_detail import KnowledgeBaseDocumentDetail, KnowledgeBaseDocumentDetailDict


class DeleteKnowledgeBaseDocumentsResponse(SdkBaseModel):
    document_details: Optional[list[KnowledgeBaseDocumentDetail]] = Field(default=UNSET, alias="documentDetails")
    """A list of objects, each of which contains information about the documents that were deleted."""


class DeleteKnowledgeBaseDocumentsResponseDict(TypedDict):
    document_details: NotRequired[list[KnowledgeBaseDocumentDetailDict]]
