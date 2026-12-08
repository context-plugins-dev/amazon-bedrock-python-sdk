from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.format_image_block_start import FormatImageBlockStartOrStr


class ImageBlockStart(SdkBaseModel):
    format: FormatImageBlockStartOrStr
    """The format of the image data that will be streamed in subsequent delta events."""


class ImageBlockStartDict(TypedDict):
    format: FormatImageBlockStartOrStr
