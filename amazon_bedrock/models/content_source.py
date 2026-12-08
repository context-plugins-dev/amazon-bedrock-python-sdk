from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .inline_memory_content import InlineMemoryContent, InlineMemoryContentDict


class ContentSource(SdkBaseModel):
    """Exactly one member is set."""

    inline: Optional[InlineMemoryContent] = UNSET


class ContentSourceDict(TypedDict):
    inline: NotRequired[InlineMemoryContentDict]
