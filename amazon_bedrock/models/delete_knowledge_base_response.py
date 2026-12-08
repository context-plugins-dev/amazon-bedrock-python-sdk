from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_delete_knowledge_base_response import StatusDeleteKnowledgeBaseResponseOrStr


class DeleteKnowledgeBaseResponse(SdkBaseModel):
    knowledge_base_id: str = Field(alias="knowledgeBaseId")
    """The unique identifier of the knowledge base that was deleted."""

    status: StatusDeleteKnowledgeBaseResponseOrStr
    """The status of the knowledge base and whether it has been successfully deleted."""


class DeleteKnowledgeBaseResponseDict(TypedDict):
    knowledge_base_id: str
    status: StatusDeleteKnowledgeBaseResponseOrStr
