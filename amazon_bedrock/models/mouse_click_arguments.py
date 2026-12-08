from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.button import ButtonOrStr


class MouseClickArguments(SdkBaseModel):
    x: int
    """The X coordinate on screen where the click occurs."""

    y: int
    """The Y coordinate on screen where the click occurs."""

    button: Optional[ButtonOrStr] = UNSET
    """The mouse button to use. Defaults to LEFT."""

    click_count: Optional[int] = Field(default=UNSET, alias="clickCount")
    """The number of clicks to perform. Valid range: 1–10. Defaults to 1."""


class MouseClickArgumentsDict(TypedDict):
    x: int
    y: int
    button: NotRequired[ButtonOrStr]
    click_count: NotRequired[int]
