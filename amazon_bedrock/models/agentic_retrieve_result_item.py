from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agentic_retrieve_source_retriever import AgenticRetrieveSourceRetriever, AgenticRetrieveSourceRetrieverDict
from .retrieval_content import RetrievalContent, RetrievalContentDict


class AgenticRetrieveResultItem(SdkBaseModel):
    content: RetrievalContent
    metadata: Optional[dict[str, dict[str, Any]]] = UNSET
    """Metadata associated with the retrieved item."""

    source_retriever: AgenticRetrieveSourceRetriever = Field(alias="sourceRetriever")


class AgenticRetrieveResultItemDict(TypedDict):
    content: RetrievalContentDict
    metadata: NotRequired[dict[str, dict[str, Any]]]
    source_retriever: AgenticRetrieveSourceRetrieverDict
