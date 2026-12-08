from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .key_press_arguments import KeyPressArguments, KeyPressArgumentsDict
from .key_shortcut_arguments import KeyShortcutArguments, KeyShortcutArgumentsDict
from .key_type_arguments import KeyTypeArguments, KeyTypeArgumentsDict
from .mouse_click_arguments import MouseClickArguments, MouseClickArgumentsDict
from .mouse_drag_arguments import MouseDragArguments, MouseDragArgumentsDict
from .mouse_move_arguments import MouseMoveArguments, MouseMoveArgumentsDict
from .mouse_scroll_arguments import MouseScrollArguments, MouseScrollArgumentsDict
from .screenshot_arguments import ScreenshotArguments, ScreenshotArgumentsDict


class BrowserAction(SdkBaseModel):
    """Exactly one member is set."""

    mouse_click: Optional[MouseClickArguments] = Field(default=UNSET, alias="mouseClick")
    mouse_move: Optional[MouseMoveArguments] = Field(default=UNSET, alias="mouseMove")
    mouse_drag: Optional[MouseDragArguments] = Field(default=UNSET, alias="mouseDrag")
    mouse_scroll: Optional[MouseScrollArguments] = Field(default=UNSET, alias="mouseScroll")
    key_type: Optional[KeyTypeArguments] = Field(default=UNSET, alias="keyType")
    key_press: Optional[KeyPressArguments] = Field(default=UNSET, alias="keyPress")
    key_shortcut: Optional[KeyShortcutArguments] = Field(default=UNSET, alias="keyShortcut")
    screenshot: Optional[ScreenshotArguments] = UNSET


class BrowserActionDict(TypedDict):
    mouse_click: NotRequired[MouseClickArgumentsDict]
    mouse_move: NotRequired[MouseMoveArgumentsDict]
    mouse_drag: NotRequired[MouseDragArgumentsDict]
    mouse_scroll: NotRequired[MouseScrollArgumentsDict]
    key_type: NotRequired[KeyTypeArgumentsDict]
    key_press: NotRequired[KeyPressArgumentsDict]
    key_shortcut: NotRequired[KeyShortcutArgumentsDict]
    screenshot: NotRequired[ScreenshotArgumentsDict]
