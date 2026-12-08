from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.audio_extraction_status import AudioExtractionStatusOrStr


class AudioExtractionConfiguration(SdkBaseModel):
    audio_extraction_status: AudioExtractionStatusOrStr = Field(alias="audioExtractionStatus")
    """Whether audio extraction is enabled or disabled."""


class AudioExtractionConfigurationDict(TypedDict):
    audio_extraction_status: AudioExtractionStatusOrStr
