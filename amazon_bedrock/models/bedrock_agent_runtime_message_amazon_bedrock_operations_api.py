from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .bedrock_agent_runtime_content_block import BedrockAgentRuntimeContentBlock, BedrockAgentRuntimeContentBlockDict
from .enums.role_bedrock_agent_runtime_message import RoleBedrockAgentRuntimeMessageOrStr


class BedrockAgentRuntimeMessageAmazonBedrockOperationsApi(SdkBaseModel):
    role: RoleBedrockAgentRuntimeMessageOrStr
    """The message's role."""

    content: list[BedrockAgentRuntimeContentBlock]
    """The message's content."""


class BedrockAgentRuntimeMessageAmazonBedrockOperationsApiDict(TypedDict):
    role: RoleBedrockAgentRuntimeMessageOrStr
    content: list[BedrockAgentRuntimeContentBlockDict]
