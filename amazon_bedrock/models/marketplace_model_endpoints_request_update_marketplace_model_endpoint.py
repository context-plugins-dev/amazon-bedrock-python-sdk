from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .endpoint_config import EndpointConfig, EndpointConfigDict


class MarketplaceModelEndpointsRequestUpdateMarketplaceModelEndpoint(SdkBaseModel):
    endpoint_config: EndpointConfig = Field(alias="endpointConfig")
    """Exactly one member is set."""

    client_request_token: Optional[str] = Field(default=UNSET, alias="clientRequestToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. This token is
    listed as not required because Amazon Web Services SDKs automatically generate it for you and set this parameter. If
    you're not using the Amazon Web Services SDK or the CLI, you must provide this token or the action will fail."""


class MarketplaceModelEndpointsRequestUpdateMarketplaceModelEndpointDict(TypedDict):
    endpoint_config: EndpointConfigDict
    client_request_token: NotRequired[str]
