from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .key_press_result import KeyPressResult, KeyPressResultDict
from .key_shortcut_result import KeyShortcutResult, KeyShortcutResultDict
from .key_type_result import KeyTypeResult, KeyTypeResultDict
from .mouse_click_result import MouseClickResult, MouseClickResultDict
from .mouse_drag_result import MouseDragResult, MouseDragResultDict
from .mouse_move_result import MouseMoveResult, MouseMoveResultDict
from .mouse_scroll_result import MouseScrollResult, MouseScrollResultDict
from .screenshot_result import ScreenshotResult, ScreenshotResultDict


class BrowserActionResult(SdkBaseModel):
    """Exactly one member is set."""

    mouse_click: Optional[MouseClickResult] = Field(default=UNSET, alias="mouseClick")
    mouse_move: Optional[MouseMoveResult] = Field(default=UNSET, alias="mouseMove")
    mouse_drag: Optional[MouseDragResult] = Field(default=UNSET, alias="mouseDrag")
    mouse_scroll: Optional[MouseScrollResult] = Field(default=UNSET, alias="mouseScroll")
    key_type: Optional[KeyTypeResult] = Field(default=UNSET, alias="keyType")
    key_press: Optional[KeyPressResult] = Field(default=UNSET, alias="keyPress")
    key_shortcut: Optional[KeyShortcutResult] = Field(default=UNSET, alias="keyShortcut")
    screenshot: Optional[ScreenshotResult] = UNSET


class BrowserActionResultDict(TypedDict):
    mouse_click: NotRequired[MouseClickResultDict]
    mouse_move: NotRequired[MouseMoveResultDict]
    mouse_drag: NotRequired[MouseDragResultDict]
    mouse_scroll: NotRequired[MouseScrollResultDict]
    key_type: NotRequired[KeyTypeResultDict]
    key_press: NotRequired[KeyPressResultDict]
    key_shortcut: NotRequired[KeyShortcutResultDict]
    screenshot: NotRequired[ScreenshotResultDict]
