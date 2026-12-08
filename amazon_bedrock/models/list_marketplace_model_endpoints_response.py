from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .marketplace_model_endpoint_summary import MarketplaceModelEndpointSummary, MarketplaceModelEndpointSummaryDict


class ListMarketplaceModelEndpointsResponse(SdkBaseModel):
    marketplace_model_endpoints: Optional[list[MarketplaceModelEndpointSummary]] = Field(
        default=UNSET, alias="marketplaceModelEndpoints"
    )
    """An array of endpoint summaries."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of results. Use this token to get the next set of results."""


class ListMarketplaceModelEndpointsResponseDict(TypedDict):
    marketplace_model_endpoints: NotRequired[list[MarketplaceModelEndpointSummaryDict]]
    next_token: NotRequired[str]
