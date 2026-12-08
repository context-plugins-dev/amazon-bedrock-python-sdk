from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .content_block_start import ContentBlockStart, ContentBlockStartDict


class ContentBlockStartEvent(SdkBaseModel):
    start: ContentBlockStart
    """Exactly one member is set."""

    content_block_index: int = Field(alias="contentBlockIndex")
    """The index for a content block start event."""


class ContentBlockStartEventDict(TypedDict):
    start: ContentBlockStartDict
    content_block_index: int
