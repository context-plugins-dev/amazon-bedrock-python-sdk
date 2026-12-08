from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.format_video_block import FormatVideoBlockOrStr
from .video_source import VideoSource, VideoSourceDict


class VideoBlock(SdkBaseModel):
    format: FormatVideoBlockOrStr
    """The block's format."""

    source: VideoSource
    """Exactly one member is set."""


class VideoBlockDict(TypedDict):
    format: FormatVideoBlockOrStr
    source: VideoSourceDict
