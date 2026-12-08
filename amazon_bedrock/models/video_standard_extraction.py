from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .video_bounding_box import VideoBoundingBox, VideoBoundingBoxDict
from .video_extraction_category import VideoExtractionCategory, VideoExtractionCategoryDict


class VideoStandardExtraction(SdkBaseModel):
    category: VideoExtractionCategory
    bounding_box: VideoBoundingBox = Field(alias="boundingBox")


class VideoStandardExtractionDict(TypedDict):
    category: VideoExtractionCategoryDict
    bounding_box: VideoBoundingBoxDict
