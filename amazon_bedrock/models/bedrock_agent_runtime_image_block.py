from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .bedrock_agent_runtime_image_source import BedrockAgentRuntimeImageSource, BedrockAgentRuntimeImageSourceDict
from .enums.format_image_block import FormatImageBlockOrStr


class BedrockAgentRuntimeImageBlock(SdkBaseModel):
    format: FormatImageBlockOrStr
    """The format of the image."""

    source: BedrockAgentRuntimeImageSource
    """Exactly one member is set."""


class BedrockAgentRuntimeImageBlockDict(TypedDict):
    format: FormatImageBlockOrStr
    source: BedrockAgentRuntimeImageSourceDict
