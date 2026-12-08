from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rerank_document import RerankDocument, RerankDocumentDict


class RerankResult(SdkBaseModel):
    index: int
    """The original index of the document from the input sources array."""

    relevance_score: float = Field(alias="relevanceScore")
    """The relevance score of the document."""

    document: Optional[RerankDocument] = UNSET


class RerankResultDict(TypedDict):
    index: int
    relevance_score: float
    document: NotRequired[RerankDocumentDict]
