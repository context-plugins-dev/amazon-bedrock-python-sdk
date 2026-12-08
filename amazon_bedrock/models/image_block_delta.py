from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_block import ErrorBlock, ErrorBlockDict
from .image_source import ImageSource, ImageSourceDict


class ImageBlockDelta(SdkBaseModel):
    source: Optional[ImageSource] = UNSET
    """Exactly one member is set."""

    error: Optional[ErrorBlock] = UNSET


class ImageBlockDeltaDict(TypedDict):
    source: NotRequired[ImageSourceDict]
    error: NotRequired[ErrorBlockDict]
