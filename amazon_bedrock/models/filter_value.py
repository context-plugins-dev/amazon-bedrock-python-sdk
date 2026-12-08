from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FilterValue(SdkBaseModel):
    """Exactly one member is set."""

    string_value: Optional[str] = Field(default=UNSET, alias="stringValue")
    """A string value for text-based filtering."""

    double_value: Optional[float] = Field(default=UNSET, alias="doubleValue")
    """A numeric value for numerical filtering and comparisons."""

    boolean_value: Optional[bool] = Field(default=UNSET, alias="booleanValue")
    """A boolean value for true/false filtering conditions."""


class FilterValueDict(TypedDict):
    string_value: NotRequired[str]
    double_value: NotRequired[float]
    boolean_value: NotRequired[bool]
