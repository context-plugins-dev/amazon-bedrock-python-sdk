from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_cache_point_block import BedrockAgentCachePointBlock, BedrockAgentCachePointBlockDict


class BedrockAgentContentBlock(SdkBaseModel):
    """Exactly one member is set."""

    text: Optional[str] = UNSET
    """The text in the message."""

    cache_point: Optional[BedrockAgentCachePointBlock] = Field(default=UNSET, alias="cachePoint")


class BedrockAgentContentBlockDict(TypedDict):
    text: NotRequired[str]
    cache_point: NotRequired[BedrockAgentCachePointBlockDict]
