from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_cache_point_block import BedrockAgentCachePointBlock, BedrockAgentCachePointBlockDict
from .bedrock_agent_tool_specification import BedrockAgentToolSpecification, BedrockAgentToolSpecificationDict


class BedrockAgentTool(SdkBaseModel):
    """Exactly one member is set."""

    tool_spec: Optional[BedrockAgentToolSpecification] = Field(default=UNSET, alias="toolSpec")
    cache_point: Optional[BedrockAgentCachePointBlock] = Field(default=UNSET, alias="cachePoint")


class BedrockAgentToolDict(TypedDict):
    tool_spec: NotRequired[BedrockAgentToolSpecificationDict]
    cache_point: NotRequired[BedrockAgentCachePointBlockDict]
