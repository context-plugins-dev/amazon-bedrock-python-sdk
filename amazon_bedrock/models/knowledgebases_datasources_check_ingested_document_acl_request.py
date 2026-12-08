from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .user_context import UserContext, UserContextDict


class KnowledgebasesDatasourcesCheckIngestedDocumentAclRequest(SdkBaseModel):
    document_id: str = Field(alias="documentId")
    """The unique identifier of the document to check access for."""

    user_context: UserContext = Field(alias="userContext")


class KnowledgebasesDatasourcesCheckIngestedDocumentAclRequestDict(TypedDict):
    document_id: str
    user_context: UserContextDict
