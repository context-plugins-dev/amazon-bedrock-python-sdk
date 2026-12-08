from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_marketplace_model_endpoint_summary import StatusMarketplaceModelEndpointSummaryOrStr


class MarketplaceModelEndpointSummary(SdkBaseModel):
    endpoint_arn: str = Field(alias="endpointArn")
    """The Amazon Resource Name (ARN) of the endpoint."""

    model_source_identifier: str = Field(alias="modelSourceIdentifier")
    """The ARN of the model from Amazon Bedrock Marketplace that is deployed on this endpoint."""

    status: Optional[StatusMarketplaceModelEndpointSummaryOrStr] = UNSET
    """The overall status of the endpoint in Amazon Bedrock Marketplace."""

    status_message: Optional[str] = Field(default=UNSET, alias="statusMessage")
    """Additional information about the overall status, if available."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the endpoint was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp when the endpoint was last updated."""


class MarketplaceModelEndpointSummaryDict(TypedDict):
    endpoint_arn: str
    model_source_identifier: str
    status: NotRequired[StatusMarketplaceModelEndpointSummaryOrStr]
    status_message: NotRequired[str]
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
