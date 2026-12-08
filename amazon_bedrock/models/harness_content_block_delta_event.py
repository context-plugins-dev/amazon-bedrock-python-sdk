from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .harness_content_block_delta import HarnessContentBlockDelta, HarnessContentBlockDeltaDict


class HarnessContentBlockDeltaEvent(SdkBaseModel):
    content_block_index: int = Field(alias="contentBlockIndex")
    """The index of the content block being updated."""

    delta: HarnessContentBlockDelta
    """Exactly one member is set."""


class HarnessContentBlockDeltaEventDict(TypedDict):
    content_block_index: int
    delta: HarnessContentBlockDeltaDict
