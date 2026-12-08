from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.period import PeriodOrStr


class RateConfig(SdkBaseModel):
    rate: float
    """The rate value for the limit. For request limits, this is the number of requests allowed per period. For token
    limits, this is the number of tokens allowed per period. For connection limits, this is the number of concurrent
    connections allowed."""

    period: PeriodOrStr
    """The time period for the rate limit. Valid values: second—Measures the rate limit over a one-second window.
    minute—Measures the rate limit over a one-minute window."""


class RateConfigDict(TypedDict):
    rate: float
    period: PeriodOrStr
