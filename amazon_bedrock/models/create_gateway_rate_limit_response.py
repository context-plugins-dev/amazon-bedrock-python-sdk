from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_bedrock_rate_limits_api import StatusAmazonBedrockRateLimitsApiOrStr
from .limit_entry import LimitEntry, LimitEntryDict


class CreateGatewayRateLimitResponse(SdkBaseModel):
    rate_limit_id: str = Field(alias="rateLimitId")
    """The unique identifier of the created rate limit."""

    gateway_identifier: str = Field(alias="gatewayIdentifier")
    """The unique identifier of the gateway."""

    description: Optional[str] = UNSET
    """The human-readable description of the rate limit."""

    dimension_keys: list[str] = Field(alias="dimensionKeys")
    """The ordered list of dimension key names that define the scope of this rate limit."""

    entries: list[LimitEntry]
    """The list of rule entries that map dimension values to rate configurations."""

    status: StatusAmazonBedrockRateLimitsApiOrStr
    """The current status of the rate limit."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the rate limit was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp when the rate limit was last updated."""


class CreateGatewayRateLimitResponseDict(TypedDict):
    rate_limit_id: str
    gateway_identifier: str
    description: NotRequired[str]
    dimension_keys: list[str]
    entries: list[LimitEntryDict]
    status: StatusAmazonBedrockRateLimitsApiOrStr
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
