from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .audio_extraction_configuration import AudioExtractionConfiguration, AudioExtractionConfigurationDict
from .image_extraction_configuration import ImageExtractionConfiguration, ImageExtractionConfigurationDict
from .video_extraction_configuration import VideoExtractionConfiguration, VideoExtractionConfigurationDict


class MediaExtractionConfiguration(SdkBaseModel):
    image_extraction_configuration: Optional[ImageExtractionConfiguration] = Field(
        default=UNSET, alias="imageExtractionConfiguration"
    )
    audio_extraction_configuration: Optional[AudioExtractionConfiguration] = Field(
        default=UNSET, alias="audioExtractionConfiguration"
    )
    video_extraction_configuration: Optional[VideoExtractionConfiguration] = Field(
        default=UNSET, alias="videoExtractionConfiguration"
    )


class MediaExtractionConfigurationDict(TypedDict):
    image_extraction_configuration: NotRequired[ImageExtractionConfigurationDict]
    audio_extraction_configuration: NotRequired[AudioExtractionConfigurationDict]
    video_extraction_configuration: NotRequired[VideoExtractionConfigurationDict]
