from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_provider_summary import CapacityProviderSummary, CapacityProviderSummaryDict


class ListCapacityProvidersOutput(SdkBaseModel):
    capacity_providers: list[CapacityProviderSummary] = Field(alias="capacityProviders")
    """The list of capacity provider summaries."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the total number of results is greater than the maxResults value provided in the request, use this token when
    making another request in the nextToken field to return the next batch of results."""


class ListCapacityProvidersOutputDict(TypedDict):
    capacity_providers: list[CapacityProviderSummaryDict]
    next_token: NotRequired[str]
