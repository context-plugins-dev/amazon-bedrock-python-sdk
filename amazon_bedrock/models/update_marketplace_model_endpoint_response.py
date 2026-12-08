from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .marketplace_model_endpoint import MarketplaceModelEndpoint, MarketplaceModelEndpointDict


class UpdateMarketplaceModelEndpointResponse(SdkBaseModel):
    marketplace_model_endpoint: MarketplaceModelEndpoint = Field(alias="marketplaceModelEndpoint")


class UpdateMarketplaceModelEndpointResponseDict(TypedDict):
    marketplace_model_endpoint: MarketplaceModelEndpointDict
