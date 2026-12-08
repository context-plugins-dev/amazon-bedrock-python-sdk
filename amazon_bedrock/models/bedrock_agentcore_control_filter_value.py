from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BedrockAgentcoreControlFilterValue(SdkBaseModel):
    """Exactly one member is set."""

    string_value: Optional[str] = Field(default=UNSET, alias="stringValue")
    """The string value for text-based filtering."""

    double_value: Optional[float] = Field(default=UNSET, alias="doubleValue")
    """The numeric value for numerical filtering and comparisons."""

    boolean_value: Optional[bool] = Field(default=UNSET, alias="booleanValue")
    """The boolean value for true/false filtering conditions."""


class BedrockAgentcoreControlFilterValueDict(TypedDict):
    string_value: NotRequired[str]
    double_value: NotRequired[float]
    boolean_value: NotRequired[bool]
