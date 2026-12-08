from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HarnessReasoningTextBlock(SdkBaseModel):
    text: str
    """The reasoning text."""

    signature: Optional[str] = UNSET
    """Signature for verifying the reasoning content."""


class HarnessReasoningTextBlockDict(TypedDict):
    text: str
    signature: NotRequired[str]
