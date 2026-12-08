from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .dimensional_price_rate import DimensionalPriceRate, DimensionalPriceRateDict


class PricingTerm(SdkBaseModel):
    rate_card: list[DimensionalPriceRate] = Field(alias="rateCard")
    """Describes a usage price for each dimension."""


class PricingTermDict(TypedDict):
    rate_card: list[DimensionalPriceRateDict]
