from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ThrottlingExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class ThrottlingExceptionErrorDict(TypedDict):
    message: NotRequired[str]
