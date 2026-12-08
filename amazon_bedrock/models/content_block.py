from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .audio_block import AudioBlock, AudioBlockDict
from .cache_point_block import CachePointBlock, CachePointBlockDict
from .citations_content_block import CitationsContentBlock, CitationsContentBlockDict
from .document_block import DocumentBlock, DocumentBlockDict
from .guardrail_converse_content_block import GuardrailConverseContentBlock, GuardrailConverseContentBlockDict
from .image_block import ImageBlock, ImageBlockDict
from .reasoning_content_block import ReasoningContentBlock, ReasoningContentBlockDict
from .search_result_block import SearchResultBlock, SearchResultBlockDict
from .tool_addition_block import ToolAdditionBlock, ToolAdditionBlockDict
from .tool_removal_block import ToolRemovalBlock, ToolRemovalBlockDict
from .tool_result_block import ToolResultBlock, ToolResultBlockDict
from .tool_use_block import ToolUseBlock, ToolUseBlockDict
from .video_block import VideoBlock, VideoBlockDict


class ContentBlock(SdkBaseModel):
    """Exactly one member is set."""

    text: Optional[str] = UNSET
    """Text to include in the message."""

    image: Optional[ImageBlock] = UNSET
    document: Optional[DocumentBlock] = UNSET
    video: Optional[VideoBlock] = UNSET
    audio: Optional[AudioBlock] = UNSET
    tool_use: Optional[ToolUseBlock] = Field(default=UNSET, alias="toolUse")
    tool_result: Optional[ToolResultBlock] = Field(default=UNSET, alias="toolResult")
    guard_content: Optional[GuardrailConverseContentBlock] = Field(default=UNSET, alias="guardContent")
    """Exactly one member is set."""

    cache_point: Optional[CachePointBlock] = Field(default=UNSET, alias="cachePoint")
    reasoning_content: Optional[ReasoningContentBlock] = Field(default=UNSET, alias="reasoningContent")
    """Exactly one member is set."""

    citations_content: Optional[CitationsContentBlock] = Field(default=UNSET, alias="citationsContent")
    search_result: Optional[SearchResultBlock] = Field(default=UNSET, alias="searchResult")
    tool_addition: Optional[ToolAdditionBlock] = Field(default=UNSET, alias="toolAddition")
    tool_removal: Optional[ToolRemovalBlock] = Field(default=UNSET, alias="toolRemoval")


class ContentBlockDict(TypedDict):
    text: NotRequired[str]
    image: NotRequired[ImageBlockDict]
    document: NotRequired[DocumentBlockDict]
    video: NotRequired[VideoBlockDict]
    audio: NotRequired[AudioBlockDict]
    tool_use: NotRequired[ToolUseBlockDict]
    tool_result: NotRequired[ToolResultBlockDict]
    guard_content: NotRequired[GuardrailConverseContentBlockDict]
    cache_point: NotRequired[CachePointBlockDict]
    reasoning_content: NotRequired[ReasoningContentBlockDict]
    citations_content: NotRequired[CitationsContentBlockDict]
    search_result: NotRequired[SearchResultBlockDict]
    tool_addition: NotRequired[ToolAdditionBlockDict]
    tool_removal: NotRequired[ToolRemovalBlockDict]
