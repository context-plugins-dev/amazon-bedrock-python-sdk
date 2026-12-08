from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ToolDescriptionConfig(SdkBaseModel):
    """Exactly one member is set."""

    text: Optional[str] = UNSET
    """The tool description as inline text."""


class ToolDescriptionConfigDict(TypedDict):
    text: NotRequired[str]
