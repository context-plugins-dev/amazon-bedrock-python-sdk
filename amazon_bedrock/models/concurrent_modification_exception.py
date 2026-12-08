from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ConcurrentModificationException(SdkBaseModel):
    message: str


class ConcurrentModificationExceptionDict(TypedDict):
    message: str
