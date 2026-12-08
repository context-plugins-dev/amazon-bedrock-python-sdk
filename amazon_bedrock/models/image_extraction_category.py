from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state import StateOrStr
from .enums.type_image_extraction_category import TypeImageExtractionCategoryOrStr


class ImageExtractionCategory(SdkBaseModel):
    state: StateOrStr
    types: Optional[list[TypeImageExtractionCategoryOrStr]] = UNSET


class ImageExtractionCategoryDict(TypedDict):
    state: StateOrStr
    types: NotRequired[list[TypeImageExtractionCategoryOrStr]]
