from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .knowledge_base_retriever_configuration import (
    KnowledgeBaseRetrieverConfiguration,
    KnowledgeBaseRetrieverConfigurationDict,
)


class RetrieverConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    knowledge_base: Optional[KnowledgeBaseRetrieverConfiguration] = Field(default=UNSET, alias="knowledgeBase")


class RetrieverConfigurationDict(TypedDict):
    knowledge_base: NotRequired[KnowledgeBaseRetrieverConfigurationDict]
