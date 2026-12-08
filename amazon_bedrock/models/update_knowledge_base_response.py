from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .knowledge_base import KnowledgeBase, KnowledgeBaseDict


class UpdateKnowledgeBaseResponse(SdkBaseModel):
    knowledge_base: KnowledgeBase = Field(alias="knowledgeBase")


class UpdateKnowledgeBaseResponseDict(TypedDict):
    knowledge_base: KnowledgeBaseDict
