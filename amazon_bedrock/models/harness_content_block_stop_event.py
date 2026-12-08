from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class HarnessContentBlockStopEvent(SdkBaseModel):
    content_block_index: int = Field(alias="contentBlockIndex")
    """The index of the content block that ended."""


class HarnessContentBlockStopEventDict(TypedDict):
    content_block_index: int
