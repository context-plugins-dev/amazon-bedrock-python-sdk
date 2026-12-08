from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.state import StateOrStr


class VideoBoundingBox(SdkBaseModel):
    state: StateOrStr


class VideoBoundingBoxDict(TypedDict):
    state: StateOrStr
