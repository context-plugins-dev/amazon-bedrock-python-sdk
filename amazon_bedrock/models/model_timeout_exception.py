from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ModelTimeoutException(SdkBaseModel):
    message: Optional[str] = UNSET


class ModelTimeoutExceptionDict(TypedDict):
    message: NotRequired[str]
