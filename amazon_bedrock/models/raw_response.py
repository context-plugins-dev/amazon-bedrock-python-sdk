from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RawResponse(SdkBaseModel):
    content: Optional[str] = UNSET
    """The foundation model's raw output content."""


class RawResponseDict(TypedDict):
    content: NotRequired[str]
