from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class HarnessToolUseBlockDelta(SdkBaseModel):
    input: str
    """The partial JSON input for the tool call."""


class HarnessToolUseBlockDeltaDict(TypedDict):
    input: str
