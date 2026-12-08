from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .marketplace_model_endpoint import MarketplaceModelEndpoint, MarketplaceModelEndpointDict


class GetMarketplaceModelEndpointResponse(SdkBaseModel):
    marketplace_model_endpoint: Optional[MarketplaceModelEndpoint] = Field(
        default=UNSET, alias="marketplaceModelEndpoint"
    )


class GetMarketplaceModelEndpointResponseDict(TypedDict):
    marketplace_model_endpoint: NotRequired[MarketplaceModelEndpointDict]
