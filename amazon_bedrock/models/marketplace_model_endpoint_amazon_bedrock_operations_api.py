from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .endpoint_config import EndpointConfig, EndpointConfigDict
from .enums.status_marketplace_model_endpoint import StatusMarketplaceModelEndpointOrStr


class MarketplaceModelEndpointAmazonBedrockOperationsApi(SdkBaseModel):
    endpoint_arn: str = Field(alias="endpointArn")
    """The Amazon Resource Name (ARN) of the endpoint."""

    model_source_identifier: str = Field(alias="modelSourceIdentifier")
    """The ARN of the model from Amazon Bedrock Marketplace that is deployed on this endpoint."""

    status: Optional[StatusMarketplaceModelEndpointOrStr] = UNSET
    """The overall status of the endpoint in Amazon Bedrock Marketplace (e.g., ACTIVE, INACTIVE)."""

    status_message: Optional[str] = Field(default=UNSET, alias="statusMessage")
    """Additional information about the overall status, if available."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the endpoint was registered."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp when the endpoint was last updated."""

    endpoint_config: EndpointConfig = Field(alias="endpointConfig")
    """Exactly one member is set."""

    endpoint_status: str = Field(alias="endpointStatus")
    """The current status of the endpoint (e.g., Creating, InService, Updating, Failed)."""

    endpoint_status_message: Optional[str] = Field(default=UNSET, alias="endpointStatusMessage")
    """Additional information about the endpoint status, if available."""


class MarketplaceModelEndpointAmazonBedrockOperationsApiDict(TypedDict):
    endpoint_arn: str
    model_source_identifier: str
    status: NotRequired[StatusMarketplaceModelEndpointOrStr]
    status_message: NotRequired[str]
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    endpoint_config: EndpointConfigDict
    endpoint_status: str
    endpoint_status_message: NotRequired[str]
