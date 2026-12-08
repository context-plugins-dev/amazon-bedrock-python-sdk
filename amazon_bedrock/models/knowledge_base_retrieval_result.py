from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .retrieval_result_content import RetrievalResultContent, RetrievalResultContentDict
from .retrieval_result_location import RetrievalResultLocation, RetrievalResultLocationDict


class KnowledgeBaseRetrievalResult(SdkBaseModel):
    content: RetrievalResultContent
    location: Optional[RetrievalResultLocation] = UNSET
    score: Optional[float] = UNSET
    """The level of relevance of the result to the query."""

    metadata: Optional[dict[str, dict[str, Any]]] = UNSET
    """Contains metadata attributes and their values for the file in the data source. For more information, see Metadata
    and filtering."""

    document_id: Optional[str] = Field(default=UNSET, alias="documentId")
    """The unique identifier of the document. Use with GetDocumentContent to retrieve the full document."""


class KnowledgeBaseRetrievalResultDict(TypedDict):
    content: RetrievalResultContentDict
    location: NotRequired[RetrievalResultLocationDict]
    score: NotRequired[float]
    metadata: NotRequired[dict[str, dict[str, Any]]]
    document_id: NotRequired[str]
