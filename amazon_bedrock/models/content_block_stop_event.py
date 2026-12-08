from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ContentBlockStopEvent(SdkBaseModel):
    content_block_index: int = Field(alias="contentBlockIndex")
    """The index for a content block."""


class ContentBlockStopEventDict(TypedDict):
    content_block_index: int
