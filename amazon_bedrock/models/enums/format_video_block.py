from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FormatVideoBlock(str, Enum):
    """The block's format."""

    MKV = "mkv"
    MOV = "mov"
    MP4 = "mp4"
    WEBM = "webm"
    FLV = "flv"
    MPEG = "mpeg"
    MPG = "mpg"
    WMV = "wmv"
    THREE_GP = "three_gp"

    __str__ = str.__str__


FormatVideoBlockOrStr: TypeAlias = Annotated[FormatVideoBlock | str, open_enum_validator(FormatVideoBlock)]
