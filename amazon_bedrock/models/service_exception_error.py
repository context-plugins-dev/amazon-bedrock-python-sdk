from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ServiceExceptionError(SdkBaseModel):
    message: str


class ServiceExceptionErrorDict(TypedDict):
    message: str
