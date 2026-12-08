from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InvalidInputExceptionError(SdkBaseModel):
    message: str


class InvalidInputExceptionErrorDict(TypedDict):
    message: str
