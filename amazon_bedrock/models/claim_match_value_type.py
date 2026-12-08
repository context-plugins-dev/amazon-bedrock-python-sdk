from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ClaimMatchValueType(SdkBaseModel):
    """Exactly one member is set."""

    match_value_string: Optional[str] = Field(default=UNSET, alias="matchValueString")
    """The string value to match for."""

    match_value_string_list: Optional[list[str]] = Field(default=UNSET, alias="matchValueStringList")
    """An array of strings to check for a match."""


class ClaimMatchValueTypeDict(TypedDict):
    match_value_string: NotRequired[str]
    match_value_string_list: NotRequired[list[str]]
