from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .retrieval_result_content import RetrievalResultContent, RetrievalResultContentDict
from .retrieval_result_location import RetrievalResultLocation, RetrievalResultLocationDict


class RetrievedReference(SdkBaseModel):
    content: Optional[RetrievalResultContent] = UNSET
    location: Optional[RetrievalResultLocation] = UNSET
    metadata: Optional[dict[str, dict[str, Any]]] = UNSET
    """Contains metadata attributes and their values for the file in the data source. For more information, see Metadata
    and filtering."""


class RetrievedReferenceDict(TypedDict):
    content: NotRequired[RetrievalResultContentDict]
    location: NotRequired[RetrievalResultLocationDict]
    metadata: NotRequired[dict[str, dict[str, Any]]]
