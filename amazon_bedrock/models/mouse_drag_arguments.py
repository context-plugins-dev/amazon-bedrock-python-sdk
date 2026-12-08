from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.button_mouse_drag_arguments import ButtonMouseDragArgumentsOrStr


class MouseDragArguments(SdkBaseModel):
    end_x: int = Field(alias="endX")
    """The ending X coordinate for the drag."""

    end_y: int = Field(alias="endY")
    """The ending Y coordinate for the drag."""

    start_x: int = Field(alias="startX")
    """The starting X coordinate for the drag."""

    start_y: int = Field(alias="startY")
    """The starting Y coordinate for the drag."""

    button: Optional[ButtonMouseDragArgumentsOrStr] = UNSET
    """The mouse button to use for the drag. Defaults to LEFT."""


class MouseDragArgumentsDict(TypedDict):
    end_x: int
    end_y: int
    start_x: int
    start_y: int
    button: NotRequired[ButtonMouseDragArgumentsOrStr]
