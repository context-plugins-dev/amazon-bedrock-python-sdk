from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .marketplace_model_endpoint_amazon_bedrock_operations_api import (
    MarketplaceModelEndpointAmazonBedrockOperationsApi,
    MarketplaceModelEndpointAmazonBedrockOperationsApiDict,
)


class RegisterMarketplaceModelEndpointResponse(SdkBaseModel):
    marketplace_model_endpoint: MarketplaceModelEndpointAmazonBedrockOperationsApi = Field(
        alias="marketplaceModelEndpoint"
    )


class RegisterMarketplaceModelEndpointResponseDict(TypedDict):
    marketplace_model_endpoint: MarketplaceModelEndpointAmazonBedrockOperationsApiDict
