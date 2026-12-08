from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .consent_portal_summary import ConsentPortalSummary, ConsentPortalSummaryDict


class ListConsentPortalsResponse(SdkBaseModel):
    consent_portals: list[ConsentPortalSummary] = Field(alias="consentPortals")
    """The list of consent portals."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use in a subsequent request to retrieve the next page of results. This value is null when there are
    no more results to return."""


class ListConsentPortalsResponseDict(TypedDict):
    consent_portals: list[ConsentPortalSummaryDict]
    next_token: NotRequired[str]
