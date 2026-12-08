from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IdentitiesListConsentPortalsRequest(SdkBaseModel):
    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of consent portals to return in a single call."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to retrieve the next page of results. Use the value returned in a previous response to request the next
    page."""


class IdentitiesListConsentPortalsRequestDict(TypedDict):
    max_results: NotRequired[int]
    next_token: NotRequired[str]
