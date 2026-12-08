from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResourceInUseException(SdkBaseModel):
    message: Optional[str] = UNSET


class ResourceInUseExceptionDict(TypedDict):
    message: NotRequired[str]
