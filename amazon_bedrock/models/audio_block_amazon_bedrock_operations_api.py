from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .audio_source import AudioSource, AudioSourceDict
from .enums.format_audio_block import FormatAudioBlockOrStr
from .error_block import ErrorBlock, ErrorBlockDict


class AudioBlockAmazonBedrockOperationsApi(SdkBaseModel):
    format: FormatAudioBlockOrStr
    """The format of the audio data, such as MP3, WAV, FLAC, or other supported audio formats."""

    source: AudioSource
    """Exactly one member is set."""

    error: Optional[ErrorBlock] = UNSET


class AudioBlockAmazonBedrockOperationsApiDict(TypedDict):
    format: FormatAudioBlockOrStr
    source: AudioSourceDict
    error: NotRequired[ErrorBlockDict]
