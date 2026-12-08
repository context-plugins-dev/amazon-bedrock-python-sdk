from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PromptMetadataEntry(SdkBaseModel):
    key: str
    """The key of a metadata tag for a prompt variant."""

    value: str
    """The value of a metadata tag for a prompt variant."""


class PromptMetadataEntryDict(TypedDict):
    key: str
    value: str
