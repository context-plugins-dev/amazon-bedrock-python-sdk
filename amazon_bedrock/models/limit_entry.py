from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rate_config import RateConfig, RateConfigDict


class LimitEntry(SdkBaseModel):
    dimensions: dict[str, str]
    """A map of dimension names to dimension values for this rule entry. Keys must match the parent rate limit's
    dimension keys. Values may use * as a wildcard, but only in trailing positions based on the dimension keys
    ordering."""

    requests: Optional[list[RateConfig]] = UNSET
    """The request rate limit configuration. Specifies the maximum number of requests allowed per time period."""

    tokens: Optional[list[RateConfig]] = UNSET
    """The token rate limit configuration. Specifies the maximum number of tokens allowed per time period."""

    connections: Optional[list[RateConfig]] = UNSET
    """The connection rate limit configuration. Specifies the maximum number of concurrent connections allowed."""


class LimitEntryDict(TypedDict):
    dimensions: dict[str, str]
    requests: NotRequired[list[RateConfigDict]]
    tokens: NotRequired[list[RateConfigDict]]
    connections: NotRequired[list[RateConfigDict]]
