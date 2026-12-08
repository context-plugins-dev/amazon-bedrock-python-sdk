from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .citations_delta import CitationsDelta, CitationsDeltaDict
from .image_block_delta import ImageBlockDelta, ImageBlockDeltaDict
from .reasoning_content_block_delta import ReasoningContentBlockDelta, ReasoningContentBlockDeltaDict
from .tool_result_block_delta import ToolResultBlockDelta, ToolResultBlockDeltaDict
from .tool_use_block_delta import ToolUseBlockDelta, ToolUseBlockDeltaDict


class ContentBlockDelta(SdkBaseModel):
    """Exactly one member is set."""

    text: Optional[str] = UNSET
    """The content text."""

    tool_use: Optional[ToolUseBlockDelta] = Field(default=UNSET, alias="toolUse")
    tool_result: Optional[list[ToolResultBlockDelta]] = Field(default=UNSET, alias="toolResult")
    """An incremental update that contains the results from a tool call."""

    reasoning_content: Optional[ReasoningContentBlockDelta] = Field(default=UNSET, alias="reasoningContent")
    """Exactly one member is set."""

    citation: Optional[CitationsDelta] = UNSET
    image: Optional[ImageBlockDelta] = UNSET


class ContentBlockDeltaDict(TypedDict):
    text: NotRequired[str]
    tool_use: NotRequired[ToolUseBlockDeltaDict]
    tool_result: NotRequired[list[ToolResultBlockDeltaDict]]
    reasoning_content: NotRequired[ReasoningContentBlockDeltaDict]
    citation: NotRequired[CitationsDeltaDict]
    image: NotRequired[ImageBlockDeltaDict]
