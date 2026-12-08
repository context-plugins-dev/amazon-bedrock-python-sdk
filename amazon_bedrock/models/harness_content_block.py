from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .harness_reasoning_content_block import HarnessReasoningContentBlock, HarnessReasoningContentBlockDict
from .harness_tool_result_block import HarnessToolResultBlock, HarnessToolResultBlockDict
from .harness_tool_use_block import HarnessToolUseBlock, HarnessToolUseBlockDict


class HarnessContentBlock(SdkBaseModel):
    """Exactly one member is set."""

    text: Optional[str] = UNSET
    """Text content."""

    tool_use: Optional[HarnessToolUseBlock] = Field(default=UNSET, alias="toolUse")
    tool_result: Optional[HarnessToolResultBlock] = Field(default=UNSET, alias="toolResult")
    reasoning_content: Optional[HarnessReasoningContentBlock] = Field(default=UNSET, alias="reasoningContent")
    """Exactly one member is set."""


class HarnessContentBlockDict(TypedDict):
    text: NotRequired[str]
    tool_use: NotRequired[HarnessToolUseBlockDict]
    tool_result: NotRequired[HarnessToolResultBlockDict]
    reasoning_content: NotRequired[HarnessReasoningContentBlockDict]
