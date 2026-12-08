from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HarnessReasoningContentBlockDelta(SdkBaseModel):
    """Exactly one member is set."""

    text: Optional[str] = UNSET
    """Reasoning text delta."""

    redacted_content: Optional[str] = Field(default=UNSET, alias="redactedContent")
    """Redacted reasoning content."""

    signature: Optional[str] = UNSET
    """Signature for the reasoning content."""


class HarnessReasoningContentBlockDeltaDict(TypedDict):
    text: NotRequired[str]
    redacted_content: NotRequired[str]
    signature: NotRequired[str]
