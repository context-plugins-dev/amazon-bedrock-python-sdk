from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_delete_gateway_rate_limit_response import StatusDeleteGatewayRateLimitResponseOrStr


class DeleteGatewayRateLimitResponse(SdkBaseModel):
    rate_limit_id: str = Field(alias="rateLimitId")
    """The unique identifier of the deleted rate limit."""

    status: StatusDeleteGatewayRateLimitResponseOrStr
    """The current status of the rate limit deletion."""


class DeleteGatewayRateLimitResponseDict(TypedDict):
    rate_limit_id: str
    status: StatusDeleteGatewayRateLimitResponseOrStr
