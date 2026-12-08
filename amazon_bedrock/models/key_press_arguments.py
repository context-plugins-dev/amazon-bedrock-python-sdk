from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class KeyPressArguments(SdkBaseModel):
    key: str
    """The key name to press (for example, enter, tab, escape)."""

    presses: Optional[int] = UNSET
    """The number of times to press the key. Valid range: 1–100. Defaults to 1."""


class KeyPressArgumentsDict(TypedDict):
    key: str
    presses: NotRequired[int]
