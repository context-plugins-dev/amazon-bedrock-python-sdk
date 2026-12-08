from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DomainFilter(SdkBaseModel):
    include: Optional[list[str]] = UNSET
    """The domains to return results from. Results from other domains are not returned."""

    exclude: Optional[list[str]] = UNSET
    """The domains to never return results from."""


class DomainFilterDict(TypedDict):
    include: NotRequired[list[str]]
    exclude: NotRequired[list[str]]
