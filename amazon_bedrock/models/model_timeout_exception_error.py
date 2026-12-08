from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ModelTimeoutExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class ModelTimeoutExceptionErrorDict(TypedDict):
    message: NotRequired[str]
