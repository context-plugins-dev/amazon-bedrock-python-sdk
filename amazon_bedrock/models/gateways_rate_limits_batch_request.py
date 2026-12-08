from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_put_limit_entry import BatchPutLimitEntry, BatchPutLimitEntryDict


class GatewaysRateLimitsBatchRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't
    specify this field, a value is randomly generated for you. If this token matches a previous request, the service
    ignores the request, but doesn't return an error. For more information, see Ensuring idempotency."""

    rate_limits: list[BatchPutLimitEntry] = Field(alias="rateLimits")
    """The complete set of rate limits for this gateway. This operation replaces all existing rate limits in a single
    request. If the operation fails, no rate limits are changed."""


class GatewaysRateLimitsBatchRequestDict(TypedDict):
    client_token: NotRequired[str]
    rate_limits: list[BatchPutLimitEntryDict]
