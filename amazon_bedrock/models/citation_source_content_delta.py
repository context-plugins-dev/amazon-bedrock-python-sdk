from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CitationSourceContentDelta(SdkBaseModel):
    text: Optional[str] = UNSET
    """An incremental update to the text content from the source document that is being cited."""


class CitationSourceContentDeltaDict(TypedDict):
    text: NotRequired[str]
