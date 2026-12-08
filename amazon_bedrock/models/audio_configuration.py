from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .audio_segmentation_configuration import AudioSegmentationConfiguration, AudioSegmentationConfigurationDict


class AudioConfiguration(SdkBaseModel):
    segmentation_configuration: AudioSegmentationConfiguration = Field(alias="segmentationConfiguration")


class AudioConfigurationDict(TypedDict):
    segmentation_configuration: AudioSegmentationConfigurationDict
