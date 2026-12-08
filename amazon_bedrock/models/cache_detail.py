from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.ttl import TtlOrStr


class CacheDetail(SdkBaseModel):
    ttl: TtlOrStr
    """TTL duration for these cached tokens"""

    input_tokens: int = Field(alias="inputTokens")
    """Number of tokens written to cache with this TTL (cache creation tokens)"""


class CacheDetailDict(TypedDict):
    ttl: TtlOrStr
    input_tokens: int
