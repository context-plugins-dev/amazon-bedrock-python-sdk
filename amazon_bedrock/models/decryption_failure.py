from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DecryptionFailure(SdkBaseModel):
    message: str


class DecryptionFailureDict(TypedDict):
    message: str
