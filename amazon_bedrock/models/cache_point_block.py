from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.ttl_cache_point_block import TtlCachePointBlockOrStr


class CachePointBlock(SdkBaseModel):
    type_: Literal["default"] = Field(default="default", alias="type")
    """Specifies the type of cache point within the CachePointBlock."""

    ttl: Optional[TtlCachePointBlockOrStr] = UNSET
    """Optional TTL duration for cache entries. When specified, enables extended TTL caching with the specified
    duration. When omitted, uses type value for caching behavior."""


class CachePointBlockDict(TypedDict):
    type_: Literal["default"]
    ttl: NotRequired[TtlCachePointBlockOrStr]
