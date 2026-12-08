from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .harness_content_block_start import HarnessContentBlockStart, HarnessContentBlockStartDict


class HarnessContentBlockStartEvent(SdkBaseModel):
    content_block_index: int = Field(alias="contentBlockIndex")
    """The index of the content block within the message."""

    start: HarnessContentBlockStart
    """Exactly one member is set."""


class HarnessContentBlockStartEventDict(TypedDict):
    content_block_index: int
    start: HarnessContentBlockStartDict
