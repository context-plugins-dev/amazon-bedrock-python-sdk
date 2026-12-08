from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class KeyShortcutArguments(SdkBaseModel):
    keys: list[str]
    """The key combination to press (for example, ["ctrl", "s"]). Maximum 5 keys."""


class KeyShortcutArgumentsDict(TypedDict):
    keys: list[str]
