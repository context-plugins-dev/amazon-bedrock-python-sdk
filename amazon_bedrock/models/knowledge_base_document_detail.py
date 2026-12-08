from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .document_identifier import DocumentIdentifier, DocumentIdentifierDict
from .enums.status_amazon_bedrock_documents_api import StatusAmazonBedrockDocumentsApiOrStr


class KnowledgeBaseDocumentDetail(SdkBaseModel):
    knowledge_base_id: str = Field(alias="knowledgeBaseId")
    """The identifier of the knowledge base that the document was ingested into or deleted from."""

    data_source_id: str = Field(alias="dataSourceId")
    """The identifier of the data source connected to the knowledge base that the document was ingested into or deleted
    from."""

    status: StatusAmazonBedrockDocumentsApiOrStr
    """The ingestion status of the document. The following statuses are possible: STARTING – You submitted the ingestion
    job containing the document. PENDING – The document is waiting to be ingested. IN_PROGRESS – The document is being
    ingested. INDEXED – The document was successfully indexed. PARTIALLY_INDEXED – The document was partially indexed.
    METADATA_PARTIALLY_INDEXED – You submitted metadata for an existing document and it was partially indexed.
    METADATA_UPDATE_FAILED – You submitted a metadata update for an existing document but it failed. FAILED – The
    document failed to be ingested. NOT_FOU"""

    identifier: DocumentIdentifier
    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """The reason for the status. Appears alongside the status IGNORED."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The date and time at which the document was last updated."""


class KnowledgeBaseDocumentDetailDict(TypedDict):
    knowledge_base_id: str
    data_source_id: str
    status: StatusAmazonBedrockDocumentsApiOrStr
    identifier: DocumentIdentifierDict
    status_reason: NotRequired[str]
    updated_at: NotRequired[RFC3339DateTime]
