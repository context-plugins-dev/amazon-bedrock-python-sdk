from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .target_summary import TargetSummary, TargetSummaryDict


class ListGatewayTargetsResponse(SdkBaseModel):
    items: list[TargetSummary]
    """The list of gateway target summaries."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the total number of results is greater than the maxResults value provided in the request, use this token when
    making another request in the nextToken field to return the next batch of results."""


class ListGatewayTargetsResponseDict(TypedDict):
    items: list[TargetSummaryDict]
    next_token: NotRequired[str]
