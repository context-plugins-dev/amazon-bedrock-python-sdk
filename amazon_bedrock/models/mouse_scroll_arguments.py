from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MouseScrollArguments(SdkBaseModel):
    x: int
    """The X coordinate on screen where the scroll occurs."""

    y: int
    """The Y coordinate on screen where the scroll occurs."""

    delta_x: Optional[int] = Field(default=UNSET, alias="deltaX")
    """The horizontal scroll delta. Valid range: -1000 to 1000."""

    delta_y: Optional[int] = Field(default=UNSET, alias="deltaY")
    """The vertical scroll delta. Valid range: -1000 to 1000. Negative values scroll down."""


class MouseScrollArgumentsDict(TypedDict):
    x: int
    y: int
    delta_x: NotRequired[int]
    delta_y: NotRequired[int]
