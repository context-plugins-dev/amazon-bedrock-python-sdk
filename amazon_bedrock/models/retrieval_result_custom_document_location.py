from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RetrievalResultCustomDocumentLocation(SdkBaseModel):
    id: Optional[str] = UNSET
    """The ID of the document."""


class RetrievalResultCustomDocumentLocationDict(TypedDict):
    id: NotRequired[str]
