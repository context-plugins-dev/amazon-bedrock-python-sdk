from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .gateway_rate_limit_detail import GatewayRateLimitDetail, GatewayRateLimitDetailDict


class BatchPutGatewayRateLimitsResponse(SdkBaseModel):
    rate_limits: list[GatewayRateLimitDetail] = Field(alias="rateLimits")
    """The resulting set of rate limits after the batch operation."""


class BatchPutGatewayRateLimitsResponseDict(TypedDict):
    rate_limits: list[GatewayRateLimitDetailDict]
