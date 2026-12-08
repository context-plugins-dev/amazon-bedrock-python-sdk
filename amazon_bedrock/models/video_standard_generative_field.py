from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state import StateOrStr
from .enums.type_video_standard_generative_field import TypeVideoStandardGenerativeFieldOrStr


class VideoStandardGenerativeField(SdkBaseModel):
    state: StateOrStr
    types: Optional[list[TypeVideoStandardGenerativeFieldOrStr]] = UNSET


class VideoStandardGenerativeFieldDict(TypedDict):
    state: StateOrStr
    types: NotRequired[list[TypeVideoStandardGenerativeFieldOrStr]]
