from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .knowledge_base_vector_search_configuration import (
    KnowledgeBaseVectorSearchConfiguration,
    KnowledgeBaseVectorSearchConfigurationDict,
)


class KnowledgeBaseRetrievalConfiguration(SdkBaseModel):
    vector_search_configuration: KnowledgeBaseVectorSearchConfiguration = Field(alias="vectorSearchConfiguration")


class KnowledgeBaseRetrievalConfigurationDict(TypedDict):
    vector_search_configuration: KnowledgeBaseVectorSearchConfigurationDict
