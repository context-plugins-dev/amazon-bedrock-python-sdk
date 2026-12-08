from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FormatAmazonBedrockConverseApi(str, Enum):
    """The format of the audio data, such as MP3, WAV, FLAC, or other supported audio formats."""

    MP3 = "mp3"
    OPUS = "opus"
    WAV = "wav"
    AAC = "aac"
    FLAC = "flac"
    MP4 = "mp4"
    OGG = "ogg"
    MKV = "mkv"
    MKA = "mka"
    X_AAC = "x-aac"
    M4A = "m4a"
    MPEG = "mpeg"
    MPGA = "mpga"
    PCM = "pcm"
    WEBM = "webm"

    __str__ = str.__str__


FormatAmazonBedrockConverseApiOrStr: TypeAlias = Annotated[
    FormatAmazonBedrockConverseApi | str, open_enum_validator(FormatAmazonBedrockConverseApi)
]
