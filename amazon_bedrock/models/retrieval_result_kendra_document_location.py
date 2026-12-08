from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RetrievalResultKendraDocumentLocation(SdkBaseModel):
    uri: Optional[str] = UNSET
    """The document's uri."""


class RetrievalResultKendraDocumentLocationDict(TypedDict):
    uri: NotRequired[str]
