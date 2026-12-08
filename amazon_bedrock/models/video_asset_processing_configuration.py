from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .video_segment_configuration import VideoSegmentConfiguration, VideoSegmentConfigurationDict


class VideoAssetProcessingConfiguration(SdkBaseModel):
    segment_configuration: Optional[VideoSegmentConfiguration] = Field(default=UNSET, alias="segmentConfiguration")
    """Exactly one member is set."""


class VideoAssetProcessingConfigurationDict(TypedDict):
    segment_configuration: NotRequired[VideoSegmentConfigurationDict]
