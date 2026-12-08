from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RerankTextDocument(SdkBaseModel):
    text: Optional[str] = UNSET
    """The text of the document."""


class RerankTextDocumentDict(TypedDict):
    text: NotRequired[str]
