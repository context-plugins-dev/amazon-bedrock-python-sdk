from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_runtime_image_block import BedrockAgentRuntimeImageBlock, BedrockAgentRuntimeImageBlockDict


class BedrockSessionContentBlock(SdkBaseModel):
    """Exactly one member is set."""

    text: Optional[str] = UNSET
    """The text in the invocation step."""

    image: Optional[BedrockAgentRuntimeImageBlock] = UNSET


class BedrockSessionContentBlockDict(TypedDict):
    text: NotRequired[str]
    image: NotRequired[BedrockAgentRuntimeImageBlockDict]
