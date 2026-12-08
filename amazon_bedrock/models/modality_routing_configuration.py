from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.jpeg import JpegOrStr
from .enums.mov import MovOrStr
from .enums.mp4 import Mp4OrStr
from .enums.png import PngOrStr


class ModalityRoutingConfiguration(SdkBaseModel):
    jpeg: Optional[JpegOrStr] = UNSET
    png: Optional[PngOrStr] = UNSET
    mp4: Optional[Mp4OrStr] = UNSET
    mov: Optional[MovOrStr] = UNSET


class ModalityRoutingConfigurationDict(TypedDict):
    jpeg: NotRequired[JpegOrStr]
    png: NotRequired[PngOrStr]
    mp4: NotRequired[Mp4OrStr]
    mov: NotRequired[MovOrStr]
