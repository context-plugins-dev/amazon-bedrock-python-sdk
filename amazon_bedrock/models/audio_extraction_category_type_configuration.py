from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transcript_configuration import TranscriptConfiguration, TranscriptConfigurationDict


class AudioExtractionCategoryTypeConfiguration(SdkBaseModel):
    transcript: Optional[TranscriptConfiguration] = UNSET


class AudioExtractionCategoryTypeConfigurationDict(TypedDict):
    transcript: NotRequired[TranscriptConfigurationDict]
