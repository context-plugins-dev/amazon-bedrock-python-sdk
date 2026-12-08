from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SeedUrl(SdkBaseModel):
    url: Optional[str] = UNSET
    """A seed or starting point URL."""


class SeedUrlDict(TypedDict):
    url: NotRequired[str]
