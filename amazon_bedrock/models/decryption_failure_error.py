from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DecryptionFailureError(SdkBaseModel):
    message: str


class DecryptionFailureErrorDict(TypedDict):
    message: str
