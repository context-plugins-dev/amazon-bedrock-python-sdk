from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.video_extraction_status import VideoExtractionStatusOrStr


class VideoExtractionConfiguration(SdkBaseModel):
    video_extraction_status: VideoExtractionStatusOrStr = Field(alias="videoExtractionStatus")
    """Whether video extraction is enabled or disabled."""


class VideoExtractionConfigurationDict(TypedDict):
    video_extraction_status: VideoExtractionStatusOrStr
