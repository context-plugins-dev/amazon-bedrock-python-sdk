from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .content_block_delta import ContentBlockDelta, ContentBlockDeltaDict


class ContentBlockDeltaEvent(SdkBaseModel):
    delta: ContentBlockDelta
    """Exactly one member is set."""

    content_block_index: int = Field(alias="contentBlockIndex")
    """The block index for a content block delta event."""


class ContentBlockDeltaEventDict(TypedDict):
    delta: ContentBlockDeltaDict
    content_block_index: int
