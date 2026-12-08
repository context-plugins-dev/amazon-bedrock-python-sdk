from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ThrottledException(SdkBaseModel):
    message: str


class ThrottledExceptionDict(TypedDict):
    message: str
