from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class KnowledgeBaseLookupInput(SdkBaseModel):
    text: Optional[str] = UNSET
    """The query made to the knowledge base."""

    knowledge_base_id: Optional[str] = Field(default=UNSET, alias="knowledgeBaseId")
    """The unique identifier of the knowledge base to look up."""


class KnowledgeBaseLookupInputDict(TypedDict):
    text: NotRequired[str]
    knowledge_base_id: NotRequired[str]
