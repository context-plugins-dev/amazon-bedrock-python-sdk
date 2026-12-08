from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HarnessSystemContentBlock(SdkBaseModel):
    """Exactly one member is set."""

    text: Optional[str] = UNSET
    """The text content of the system prompt block."""


class HarnessSystemContentBlockDict(TypedDict):
    text: NotRequired[str]
