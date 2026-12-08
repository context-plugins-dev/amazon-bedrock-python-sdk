from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.format_image_block import FormatImageBlockOrStr
from .error_block import ErrorBlock, ErrorBlockDict
from .image_source import ImageSource, ImageSourceDict


class ImageBlock(SdkBaseModel):
    format: FormatImageBlockOrStr
    """The format of the image."""

    source: ImageSource
    """Exactly one member is set."""

    error: Optional[ErrorBlock] = UNSET


class ImageBlockDict(TypedDict):
    format: FormatImageBlockOrStr
    source: ImageSourceDict
    error: NotRequired[ErrorBlockDict]
