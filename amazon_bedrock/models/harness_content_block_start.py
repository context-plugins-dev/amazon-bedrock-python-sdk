from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .harness_tool_result_block_start import HarnessToolResultBlockStart, HarnessToolResultBlockStartDict
from .harness_tool_use_block_start import HarnessToolUseBlockStart, HarnessToolUseBlockStartDict


class HarnessContentBlockStart(SdkBaseModel):
    """Exactly one member is set."""

    tool_use: Optional[HarnessToolUseBlockStart] = Field(default=UNSET, alias="toolUse")
    tool_result: Optional[HarnessToolResultBlockStart] = Field(default=UNSET, alias="toolResult")


class HarnessContentBlockStartDict(TypedDict):
    tool_use: NotRequired[HarnessToolUseBlockStartDict]
    tool_result: NotRequired[HarnessToolResultBlockStartDict]
