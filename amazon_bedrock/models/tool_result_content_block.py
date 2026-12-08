from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .document_block import DocumentBlock, DocumentBlockDict
from .image_block import ImageBlock, ImageBlockDict
from .search_result_block import SearchResultBlock, SearchResultBlockDict
from .video_block import VideoBlock, VideoBlockDict


class ToolResultContentBlock(SdkBaseModel):
    """Exactly one member is set."""

    json_value: Optional[dict[str, Any]] = Field(default=UNSET, alias="json")
    """A tool result that is JSON format data."""

    text: Optional[str] = UNSET
    """A tool result that is text."""

    image: Optional[ImageBlock] = UNSET
    document: Optional[DocumentBlock] = UNSET
    video: Optional[VideoBlock] = UNSET
    search_result: Optional[SearchResultBlock] = Field(default=UNSET, alias="searchResult")


class ToolResultContentBlockDict(TypedDict):
    json_value: NotRequired[dict[str, Any]]
    text: NotRequired[str]
    image: NotRequired[ImageBlockDict]
    document: NotRequired[DocumentBlockDict]
    video: NotRequired[VideoBlockDict]
    search_result: NotRequired[SearchResultBlockDict]
