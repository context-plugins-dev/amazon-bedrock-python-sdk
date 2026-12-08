from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .limit_entry import LimitEntry, LimitEntryDict


class GatewaysRateLimitsRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't
    specify this field, a value is randomly generated for you. If this token matches a previous request, the service
    ignores the request, but doesn't return an error. For more information, see Ensuring idempotency."""

    rate_limit_id: Optional[str] = Field(default=UNSET, alias="rateLimitId")
    """An optional customer-defined identifier for the rate limit. If not provided, the system generates one."""

    description: Optional[str] = UNSET
    """An optional human-readable description for this rate limit. If not provided, the rate limit is created without a
    description."""

    dimension_keys: list[str] = Field(alias="dimensionKeys")
    """The ordered list of dimension key names that define the scope of this rate limit. Must be unique per gateway—no
    two rate limits can share the same dimension keys."""

    entries: list[LimitEntry]
    """The rule entries that map dimension values to rate configurations."""


class GatewaysRateLimitsRequestDict(TypedDict):
    client_token: NotRequired[str]
    rate_limit_id: NotRequired[str]
    description: NotRequired[str]
    dimension_keys: list[str]
    entries: list[LimitEntryDict]
