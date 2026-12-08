from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CitationSourceContent(SdkBaseModel):
    """Exactly one member is set."""

    text: Optional[str] = UNSET
    """The text content from the source document that is being cited."""


class CitationSourceContentDict(TypedDict):
    text: NotRequired[str]
