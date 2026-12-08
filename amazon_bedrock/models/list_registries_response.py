from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .registry_summary import RegistrySummary, RegistrySummaryDict


class ListRegistriesResponse(SdkBaseModel):
    registries: list[RegistrySummary]
    """The list of registry summaries. For details about the fields in each summary, see the RegistrySummary data
    type."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the total number of results is greater than the maxResults value provided in the request, use this token when
    making another request in the nextToken field to return the next batch of results."""


class ListRegistriesResponseDict(TypedDict):
    registries: list[RegistrySummaryDict]
    next_token: NotRequired[str]
