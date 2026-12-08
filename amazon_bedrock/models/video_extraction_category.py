from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state import StateOrStr
from .enums.type_video_extraction_category import TypeVideoExtractionCategoryOrStr


class VideoExtractionCategory(SdkBaseModel):
    state: StateOrStr
    types: Optional[list[TypeVideoExtractionCategoryOrStr]] = UNSET


class VideoExtractionCategoryDict(TypedDict):
    state: StateOrStr
    types: NotRequired[list[TypeVideoExtractionCategoryOrStr]]
