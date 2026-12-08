from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .document_identifier import DocumentIdentifier, DocumentIdentifierDict


class KnowledgebasesDatasourcesDocumentsGetDocumentsRequest(SdkBaseModel):
    document_identifiers: list[DocumentIdentifier] = Field(alias="documentIdentifiers")
    """A list of objects, each of which contains information to identify a document for which to retrieve
    information."""


class KnowledgebasesDatasourcesDocumentsGetDocumentsRequestDict(TypedDict):
    document_identifiers: list[DocumentIdentifierDict]
