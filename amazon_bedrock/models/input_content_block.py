from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InputContentBlock(SdkBaseModel):
    path: str
    """The path to the input content."""

    text: Optional[str] = UNSET
    """The text input content."""

    blob: Optional[str] = UNSET
    """The binary input content."""


class InputContentBlockDict(TypedDict):
    path: str
    text: NotRequired[str]
    blob: NotRequired[str]
