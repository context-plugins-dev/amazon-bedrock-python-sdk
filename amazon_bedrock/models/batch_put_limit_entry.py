from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .limit_entry import LimitEntry, LimitEntryDict


class BatchPutLimitEntry(SdkBaseModel):
    rate_limit_id: Optional[str] = Field(default=UNSET, alias="rateLimitId")
    """The unique identifier of the rate limit. If provided, the service uses it for upsert matching against existing
    rate limits."""

    description: Optional[str] = UNSET
    """An optional human-readable description for this rate limit. If not provided, the rate limit is created without a
    description."""

    dimension_keys: list[str] = Field(alias="dimensionKeys")
    """The ordered list of dimension key names that define the scope of this rate limit."""

    entries: list[LimitEntry]
    """The list of rule entries that map dimension values to rate configurations."""


class BatchPutLimitEntryDict(TypedDict):
    rate_limit_id: NotRequired[str]
    description: NotRequired[str]
    dimension_keys: list[str]
    entries: list[LimitEntryDict]
