from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cache_point_block import CachePointBlock, CachePointBlockDict
from .guardrail_converse_content_block import GuardrailConverseContentBlock, GuardrailConverseContentBlockDict


class SystemContentBlock(SdkBaseModel):
    """Exactly one member is set."""

    text: Optional[str] = UNSET
    """A system prompt for the model."""

    guard_content: Optional[GuardrailConverseContentBlock] = Field(default=UNSET, alias="guardContent")
    """Exactly one member is set."""

    cache_point: Optional[CachePointBlock] = Field(default=UNSET, alias="cachePoint")


class SystemContentBlockDict(TypedDict):
    text: NotRequired[str]
    guard_content: NotRequired[GuardrailConverseContentBlockDict]
    cache_point: NotRequired[CachePointBlockDict]
