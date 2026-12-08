from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_rerank_document import TypeRerankDocumentOrStr
from .rerank_text_document import RerankTextDocument, RerankTextDocumentDict


class RerankDocument(SdkBaseModel):
    type_: TypeRerankDocumentOrStr = Field(alias="type")
    """The type of document to rerank."""

    text_document: Optional[RerankTextDocument] = Field(default=UNSET, alias="textDocument")
    json_document: Optional[dict[str, Any]] = Field(default=UNSET, alias="jsonDocument")
    """Contains a JSON document to rerank."""


class RerankDocumentDict(TypedDict):
    type_: TypeRerankDocumentOrStr
    text_document: NotRequired[RerankTextDocumentDict]
    json_document: NotRequired[dict[str, Any]]
