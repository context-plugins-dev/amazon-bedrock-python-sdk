from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .knowledge_base_document import KnowledgeBaseDocument, KnowledgeBaseDocumentDict


class KnowledgebasesDatasourcesDocumentsRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token
    matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information,
    see Ensuring idempotency."""

    documents: list[KnowledgeBaseDocument]
    """A list of objects, each of which contains information about the documents to add."""


class KnowledgebasesDatasourcesDocumentsRequestDict(TypedDict):
    client_token: NotRequired[str]
    documents: list[KnowledgeBaseDocumentDict]
