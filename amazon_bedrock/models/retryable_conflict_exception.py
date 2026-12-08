from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RetryableConflictException(SdkBaseModel):
    message: str


class RetryableConflictExceptionDict(TypedDict):
    message: str
