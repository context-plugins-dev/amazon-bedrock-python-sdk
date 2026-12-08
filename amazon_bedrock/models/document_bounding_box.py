from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.state import StateOrStr


class DocumentBoundingBox(SdkBaseModel):
    state: StateOrStr


class DocumentBoundingBoxDict(TypedDict):
    state: StateOrStr
