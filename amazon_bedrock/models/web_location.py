from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WebLocation(SdkBaseModel):
    url: Optional[str] = UNSET
    """The URL that was cited when performing a web search."""

    domain: Optional[str] = UNSET
    """The domain that was cited when performing a web search."""


class WebLocationDict(TypedDict):
    url: NotRequired[str]
    domain: NotRequired[str]
