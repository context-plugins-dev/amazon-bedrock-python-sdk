from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .knowledge_base_retrieval_configuration import (
    KnowledgeBaseRetrievalConfiguration,
    KnowledgeBaseRetrievalConfigurationDict,
)


class RetrieveConfig(SdkBaseModel):
    knowledge_base_id: str = Field(alias="knowledgeBaseId")
    """The unique identifier of the knowledge base."""

    knowledge_base_retrieval_configuration: KnowledgeBaseRetrievalConfiguration = Field(
        alias="knowledgeBaseRetrievalConfiguration"
    )


class RetrieveConfigDict(TypedDict):
    knowledge_base_id: str
    knowledge_base_retrieval_configuration: KnowledgeBaseRetrievalConfigurationDict
