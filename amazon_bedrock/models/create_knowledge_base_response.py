from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .knowledge_base import KnowledgeBase, KnowledgeBaseDict


class CreateKnowledgeBaseResponse(SdkBaseModel):
    knowledge_base: KnowledgeBase = Field(alias="knowledgeBase")


class CreateKnowledgeBaseResponseDict(TypedDict):
    knowledge_base: KnowledgeBaseDict
