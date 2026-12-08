from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Amount(SdkBaseModel):
    value: str
    """The numeric value of the amount."""

    currency: Literal["USD"] = "USD"
    """The currency code for the amount."""


class AmountDict(TypedDict):
    value: str
    currency: Literal["USD"]
