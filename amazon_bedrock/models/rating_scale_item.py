from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .rating_scale_item_value import RatingScaleItemValue, RatingScaleItemValueDict


class RatingScaleItem(SdkBaseModel):
    definition: str
    """Defines the definition for one rating in a custom metric rating scale."""

    value: RatingScaleItemValue
    """Exactly one member is set."""


class RatingScaleItemDict(TypedDict):
    definition: str
    value: RatingScaleItemValueDict
