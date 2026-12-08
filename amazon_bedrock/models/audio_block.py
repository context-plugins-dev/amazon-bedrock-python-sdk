from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .audio_source import AudioSource, AudioSourceDict
from .enums.format_amazon_bedrock_converse_api import FormatAmazonBedrockConverseApiOrStr
from .error_block import ErrorBlock, ErrorBlockDict


class AudioBlock(SdkBaseModel):
    format: FormatAmazonBedrockConverseApiOrStr
    """The format of the audio data, such as MP3, WAV, FLAC, or other supported audio formats."""

    source: AudioSource
    """Exactly one member is set."""

    error: Optional[ErrorBlock] = UNSET


class AudioBlockDict(TypedDict):
    format: FormatAmazonBedrockConverseApiOrStr
    source: AudioSourceDict
    error: NotRequired[ErrorBlockDict]
