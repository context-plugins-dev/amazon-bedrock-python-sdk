from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .rerank_document import RerankDocument, RerankDocumentDict


class RerankSource(SdkBaseModel):
    type_: Literal["INLINE"] = Field(default="INLINE", alias="type")
    """The type of the source."""

    inline_document_source: RerankDocument = Field(alias="inlineDocumentSource")


class RerankSourceDict(TypedDict):
    type_: Literal["INLINE"]
    inline_document_source: RerankDocumentDict
