from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state import StateOrStr
from .enums.type_image_standard_generative_field import TypeImageStandardGenerativeFieldOrStr


class ImageStandardGenerativeField(SdkBaseModel):
    state: StateOrStr
    types: Optional[list[TypeImageStandardGenerativeFieldOrStr]] = UNSET


class ImageStandardGenerativeFieldDict(TypedDict):
    state: StateOrStr
    types: NotRequired[list[TypeImageStandardGenerativeFieldOrStr]]
