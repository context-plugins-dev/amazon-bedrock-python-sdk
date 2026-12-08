from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_knowledge_base_query import TypeKnowledgeBaseQueryOrStr
from .input_image import InputImage, InputImageDict


class KnowledgeBaseQuery(SdkBaseModel):
    type_: Optional[TypeKnowledgeBaseQueryOrStr] = Field(default=UNSET, alias="type")
    """The type of query being performed."""

    text: Optional[str] = UNSET
    """The text of the query made to the knowledge base."""

    image: Optional[InputImage] = UNSET


class KnowledgeBaseQueryDict(TypedDict):
    type_: NotRequired[TypeKnowledgeBaseQueryOrStr]
    text: NotRequired[str]
    image: NotRequired[InputImageDict]
