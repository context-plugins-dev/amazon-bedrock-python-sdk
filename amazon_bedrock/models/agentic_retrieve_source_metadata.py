from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.retrieval_type import RetrievalTypeOrStr


class AgenticRetrieveSourceMetadata(SdkBaseModel):
    identifier: Optional[str] = UNSET
    """The identifier of the retrieval source."""

    retrieval_type: Optional[RetrievalTypeOrStr] = Field(default=UNSET, alias="retrievalType")
    """The type of retrieval source."""


class AgenticRetrieveSourceMetadataDict(TypedDict):
    identifier: NotRequired[str]
    retrieval_type: NotRequired[RetrievalTypeOrStr]
