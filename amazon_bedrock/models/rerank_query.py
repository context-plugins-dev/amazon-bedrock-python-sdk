from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .rerank_text_document import RerankTextDocument, RerankTextDocumentDict


class RerankQuery(SdkBaseModel):
    type_: Literal["TEXT"] = Field(default="TEXT", alias="type")
    """The type of the query."""

    text_query: RerankTextDocument = Field(alias="textQuery")


class RerankQueryDict(TypedDict):
    type_: Literal["TEXT"]
    text_query: RerankTextDocumentDict
