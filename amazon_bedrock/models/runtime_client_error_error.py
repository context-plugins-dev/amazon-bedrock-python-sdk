from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RuntimeClientErrorError(SdkBaseModel):
    message: Optional[str] = UNSET


class RuntimeClientErrorErrorDict(TypedDict):
    message: NotRequired[str]
