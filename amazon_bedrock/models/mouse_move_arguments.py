from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MouseMoveArguments(SdkBaseModel):
    x: int
    """The target X coordinate on screen."""

    y: int
    """The target Y coordinate on screen."""


class MouseMoveArgumentsDict(TypedDict):
    x: int
    y: int
