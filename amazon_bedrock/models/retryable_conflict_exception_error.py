from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RetryableConflictExceptionError(SdkBaseModel):
    message: str


class RetryableConflictExceptionErrorDict(TypedDict):
    message: str
