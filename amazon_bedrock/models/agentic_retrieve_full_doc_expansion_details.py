from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agentic_retrieve_source_retriever import AgenticRetrieveSourceRetriever, AgenticRetrieveSourceRetrieverDict


class AgenticRetrieveFullDocExpansionDetails(SdkBaseModel):
    document_id: Optional[str] = Field(default=UNSET, alias="documentId")
    """The identifier of the document to expand."""

    source_retriever: Optional[AgenticRetrieveSourceRetriever] = Field(default=UNSET, alias="sourceRetriever")


class AgenticRetrieveFullDocExpansionDetailsDict(TypedDict):
    document_id: NotRequired[str]
    source_retriever: NotRequired[AgenticRetrieveSourceRetrieverDict]
