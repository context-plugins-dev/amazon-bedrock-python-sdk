from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .limit_entry import LimitEntry, LimitEntryDict


class GatewaysRateLimitsRequestUpdateGatewayRateLimit(SdkBaseModel):
    description: Optional[str] = UNSET
    """The updated human-readable description for this rate limit."""

    entries: list[LimitEntry]
    """The updated rule entries. The dimension keys are immutable after creation and cannot be changed."""


class GatewaysRateLimitsRequestUpdateGatewayRateLimitDict(TypedDict):
    description: NotRequired[str]
    entries: list[LimitEntryDict]
