from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ToolUseBlockDelta(SdkBaseModel):
    input: str
    """The input for a requested tool."""


class ToolUseBlockDeltaDict(TypedDict):
    input: str
