from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .audio_standard_output_configuration import AudioStandardOutputConfiguration, AudioStandardOutputConfigurationDict
from .document_standard_output_configuration import (
    DocumentStandardOutputConfiguration,
    DocumentStandardOutputConfigurationDict,
)
from .image_standard_output_configuration import ImageStandardOutputConfiguration, ImageStandardOutputConfigurationDict
from .video_standard_output_configuration import VideoStandardOutputConfiguration, VideoStandardOutputConfigurationDict


class StandardOutputConfiguration(SdkBaseModel):
    document: Optional[DocumentStandardOutputConfiguration] = UNSET
    image: Optional[ImageStandardOutputConfiguration] = UNSET
    video: Optional[VideoStandardOutputConfiguration] = UNSET
    audio: Optional[AudioStandardOutputConfiguration] = UNSET


class StandardOutputConfigurationDict(TypedDict):
    document: NotRequired[DocumentStandardOutputConfigurationDict]
    image: NotRequired[ImageStandardOutputConfigurationDict]
    video: NotRequired[VideoStandardOutputConfigurationDict]
    audio: NotRequired[AudioStandardOutputConfigurationDict]
