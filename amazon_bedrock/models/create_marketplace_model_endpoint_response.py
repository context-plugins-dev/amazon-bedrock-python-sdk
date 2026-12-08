from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .marketplace_model_endpoint import MarketplaceModelEndpoint, MarketplaceModelEndpointDict


class CreateMarketplaceModelEndpointResponse(SdkBaseModel):
    marketplace_model_endpoint: MarketplaceModelEndpoint = Field(alias="marketplaceModelEndpoint")


class CreateMarketplaceModelEndpointResponseDict(TypedDict):
    marketplace_model_endpoint: MarketplaceModelEndpointDict
