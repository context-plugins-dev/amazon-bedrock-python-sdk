from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_cache_point_block import BedrockAgentCachePointBlock, BedrockAgentCachePointBlockDict


class BedrockAgentSystemContentBlock(SdkBaseModel):
    """Exactly one member is set."""

    text: Optional[str] = UNSET
    """The text in the system prompt."""

    cache_point: Optional[BedrockAgentCachePointBlock] = Field(default=UNSET, alias="cachePoint")


class BedrockAgentSystemContentBlockDict(TypedDict):
    text: NotRequired[str]
    cache_point: NotRequired[BedrockAgentCachePointBlockDict]
