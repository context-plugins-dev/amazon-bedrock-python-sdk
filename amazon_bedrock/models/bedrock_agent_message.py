from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .bedrock_agent_content_block import BedrockAgentContentBlock, BedrockAgentContentBlockDict
from .enums.role_amazon_bedrock_flows_api import RoleAmazonBedrockFlowsApiOrStr


class BedrockAgentMessage(SdkBaseModel):
    role: RoleAmazonBedrockFlowsApiOrStr
    """The role that the message belongs to."""

    content: list[BedrockAgentContentBlock]
    """The content in the message."""


class BedrockAgentMessageDict(TypedDict):
    role: RoleAmazonBedrockFlowsApiOrStr
    content: list[BedrockAgentContentBlockDict]
