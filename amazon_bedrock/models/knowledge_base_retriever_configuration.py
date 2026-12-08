from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .retrieval_overrides import RetrievalOverrides, RetrievalOverridesDict


class KnowledgeBaseRetrieverConfiguration(SdkBaseModel):
    knowledge_base_id: str = Field(alias="knowledgeBaseId")
    """The unique identifier of the knowledge base."""

    retrieval_overrides: Optional[RetrievalOverrides] = Field(default=UNSET, alias="retrievalOverrides")


class KnowledgeBaseRetrieverConfigurationDict(TypedDict):
    knowledge_base_id: str
    retrieval_overrides: NotRequired[RetrievalOverridesDict]
