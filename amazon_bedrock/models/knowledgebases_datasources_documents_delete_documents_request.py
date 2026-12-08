from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .document_identifier import DocumentIdentifier, DocumentIdentifierDict


class KnowledgebasesDatasourcesDocumentsDeleteDocumentsRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token
    matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information,
    see Ensuring idempotency."""

    document_identifiers: list[DocumentIdentifier] = Field(alias="documentIdentifiers")
    """A list of objects, each of which contains information to identify a document to delete."""


class KnowledgebasesDatasourcesDocumentsDeleteDocumentsRequestDict(TypedDict):
    client_token: NotRequired[str]
    document_identifiers: list[DocumentIdentifierDict]
