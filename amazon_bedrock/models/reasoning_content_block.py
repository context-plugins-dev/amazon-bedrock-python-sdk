from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .reasoning_text_block import ReasoningTextBlock, ReasoningTextBlockDict


class ReasoningContentBlock(SdkBaseModel):
    """Exactly one member is set."""

    reasoning_text: Optional[ReasoningTextBlock] = Field(default=UNSET, alias="reasoningText")
    redacted_content: Optional[str] = Field(default=UNSET, alias="redactedContent")
    """The content in the reasoning that was encrypted by the model provider for safety reasons. The encryption doesn't
    affect the quality of responses."""


class ReasoningContentBlockDict(TypedDict):
    reasoning_text: NotRequired[ReasoningTextBlockDict]
    redacted_content: NotRequired[str]
