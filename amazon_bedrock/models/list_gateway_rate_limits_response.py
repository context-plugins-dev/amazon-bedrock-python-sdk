from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .gateway_rate_limit_detail import GatewayRateLimitDetail, GatewayRateLimitDetailDict


class ListGatewayRateLimitsResponse(SdkBaseModel):
    rate_limits: list[GatewayRateLimitDetail] = Field(alias="rateLimits")
    """The list of rate limits for the gateway."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next page of results. If this value is absent, there are no more results to retrieve."""


class ListGatewayRateLimitsResponseDict(TypedDict):
    rate_limits: list[GatewayRateLimitDetailDict]
    next_token: NotRequired[str]
