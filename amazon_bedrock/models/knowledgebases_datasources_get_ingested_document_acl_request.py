from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class KnowledgebasesDatasourcesGetIngestedDocumentAclRequest(SdkBaseModel):
    document_id: str = Field(alias="documentId")
    """The unique identifier of the document to retrieve the ingested access control list (ACL) for."""


class KnowledgebasesDatasourcesGetIngestedDocumentAclRequestDict(TypedDict):
    document_id: str
