from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ErrorBlock(SdkBaseModel):
    message: Optional[str] = UNSET
    """A human-readable error message describing what went wrong during content processing."""


class ErrorBlockDict(TypedDict):
    message: NotRequired[str]
