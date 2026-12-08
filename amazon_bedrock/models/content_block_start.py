from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image_block_start import ImageBlockStart, ImageBlockStartDict
from .tool_result_block_start import ToolResultBlockStart, ToolResultBlockStartDict
from .tool_use_block_start import ToolUseBlockStart, ToolUseBlockStartDict


class ContentBlockStart(SdkBaseModel):
    """Exactly one member is set."""

    tool_use: Optional[ToolUseBlockStart] = Field(default=UNSET, alias="toolUse")
    tool_result: Optional[ToolResultBlockStart] = Field(default=UNSET, alias="toolResult")
    image: Optional[ImageBlockStart] = UNSET


class ContentBlockStartDict(TypedDict):
    tool_use: NotRequired[ToolUseBlockStartDict]
    tool_result: NotRequired[ToolResultBlockStartDict]
    image: NotRequired[ImageBlockStartDict]
