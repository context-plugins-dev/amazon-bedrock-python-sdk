from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_knowledge_base_summary import StatusKnowledgeBaseSummaryOrStr


class KnowledgeBaseSummary(SdkBaseModel):
    knowledge_base_id: str = Field(alias="knowledgeBaseId")
    """The unique identifier of the knowledge base."""

    name: str
    """The name of the knowledge base."""

    description: Optional[str] = UNSET
    """The description of the knowledge base."""

    status: StatusKnowledgeBaseSummaryOrStr
    """The status of the knowledge base."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The time the knowledge base was last updated."""


class KnowledgeBaseSummaryDict(TypedDict):
    knowledge_base_id: str
    name: str
    description: NotRequired[str]
    status: StatusKnowledgeBaseSummaryOrStr
    updated_at: RFC3339DateTime
