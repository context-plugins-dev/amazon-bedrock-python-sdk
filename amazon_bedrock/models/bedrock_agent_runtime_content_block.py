from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BedrockAgentRuntimeContentBlock(SdkBaseModel):
    """Exactly one member is set."""

    text: Optional[str] = UNSET
    """The block's text."""


class BedrockAgentRuntimeContentBlockDict(TypedDict):
    text: NotRequired[str]
