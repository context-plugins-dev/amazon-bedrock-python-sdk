from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.format import FormatOrStr
from .image_input_source import ImageInputSource, ImageInputSourceDict


class ImageInput(SdkBaseModel):
    format: FormatOrStr
    """The type of image in the result."""

    source: ImageInputSource
    """Exactly one member is set."""


class ImageInputDict(TypedDict):
    format: FormatOrStr
    source: ImageInputSourceDict
