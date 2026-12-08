from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.state import StateOrStr


class ImageBoundingBox(SdkBaseModel):
    state: StateOrStr


class ImageBoundingBoxDict(TypedDict):
    state: StateOrStr
