from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .video_segmentation_configuration import VideoSegmentationConfiguration, VideoSegmentationConfigurationDict


class VideoConfiguration(SdkBaseModel):
    segmentation_configuration: VideoSegmentationConfiguration = Field(alias="segmentationConfiguration")


class VideoConfigurationDict(TypedDict):
    segmentation_configuration: VideoSegmentationConfigurationDict
