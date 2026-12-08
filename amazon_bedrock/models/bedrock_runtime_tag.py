from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BedrockRuntimeTag(SdkBaseModel):
    key: str
    """The tag's key."""

    value: str
    """The tag's value."""


class BedrockRuntimeTagDict(TypedDict):
    key: str
    value: str
