from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DimensionalPriceRate(SdkBaseModel):
    dimension: Optional[str] = UNSET
    """Dimension for the price rate."""

    price: Optional[str] = UNSET
    """Single-dimensional rate information."""

    description: Optional[str] = UNSET
    """Description of the price rate."""

    unit: Optional[str] = UNSET
    """Unit associated with the price."""


class DimensionalPriceRateDict(TypedDict):
    dimension: NotRequired[str]
    price: NotRequired[str]
    description: NotRequired[str]
    unit: NotRequired[str]
