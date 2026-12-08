from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .harness_reasoning_text_block import HarnessReasoningTextBlock, HarnessReasoningTextBlockDict


class HarnessReasoningContentBlock(SdkBaseModel):
    """Exactly one member is set."""

    reasoning_text: Optional[HarnessReasoningTextBlock] = Field(default=UNSET, alias="reasoningText")
    redacted_content: Optional[str] = Field(default=UNSET, alias="redactedContent")
    """Redacted reasoning content."""


class HarnessReasoningContentBlockDict(TypedDict):
    reasoning_text: NotRequired[HarnessReasoningTextBlockDict]
    redacted_content: NotRequired[str]
