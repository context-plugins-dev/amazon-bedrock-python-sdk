from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .gateway_summary import GatewaySummary, GatewaySummaryDict


class ListGatewaysResponse(SdkBaseModel):
    items: list[GatewaySummary]
    """The list of gateway summaries."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the total number of results is greater than the maxResults value provided in the request, use this token when
    making another request in the nextToken field to return the next batch of results."""


class ListGatewaysResponseDict(TypedDict):
    items: list[GatewaySummaryDict]
    next_token: NotRequired[str]
