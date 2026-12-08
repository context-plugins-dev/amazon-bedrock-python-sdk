from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DocumentContentBlock(SdkBaseModel):
    """Exactly one member is set."""

    text: Optional[str] = UNSET
    """The text content of the document."""


class DocumentContentBlockDict(TypedDict):
    text: NotRequired[str]
