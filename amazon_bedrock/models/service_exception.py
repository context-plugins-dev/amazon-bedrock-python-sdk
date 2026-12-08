from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ServiceException(SdkBaseModel):
    message: str


class ServiceExceptionDict(TypedDict):
    message: str
