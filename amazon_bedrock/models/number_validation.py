from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NumberValidation(SdkBaseModel):
    min_value: Optional[float] = Field(default=UNSET, alias="minValue")
    """Minimum allowed value."""

    max_value: Optional[float] = Field(default=UNSET, alias="maxValue")
    """Maximum allowed value."""


class NumberValidationDict(TypedDict):
    min_value: NotRequired[float]
    max_value: NotRequired[float]
