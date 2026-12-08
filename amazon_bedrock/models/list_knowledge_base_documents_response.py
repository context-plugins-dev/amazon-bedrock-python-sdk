from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .knowledge_base_document_detail import KnowledgeBaseDocumentDetail, KnowledgeBaseDocumentDetailDict


class ListKnowledgeBaseDocumentsResponse(SdkBaseModel):
    document_details: list[KnowledgeBaseDocumentDetail] = Field(alias="documentDetails")
    """A list of objects, each of which contains information about the documents that were retrieved."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the total number of results is greater than the maxResults value provided in the request, use this token when
    making another request in the nextToken field to return the next batch of results."""


class ListKnowledgeBaseDocumentsResponseDict(TypedDict):
    document_details: list[KnowledgeBaseDocumentDetailDict]
    next_token: NotRequired[str]
