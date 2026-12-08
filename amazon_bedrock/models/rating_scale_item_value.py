from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RatingScaleItemValue(SdkBaseModel):
    """Exactly one member is set."""

    string_value: Optional[str] = Field(default=UNSET, alias="stringValue")
    """A string representing the value for a rating in a custom metric rating scale."""

    float_value: Optional[float] = Field(default=UNSET, alias="floatValue")
    """A floating point number representing the value for a rating in a custom metric rating scale."""


class RatingScaleItemValueDict(TypedDict):
    string_value: NotRequired[str]
    float_value: NotRequired[float]
