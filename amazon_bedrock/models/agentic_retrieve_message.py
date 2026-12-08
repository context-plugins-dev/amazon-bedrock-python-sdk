from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .agentic_retrieve_message_content import AgenticRetrieveMessageContent, AgenticRetrieveMessageContentDict
from .enums.role_amazon_bedrock_operations_api import RoleAmazonBedrockOperationsApiOrStr


class AgenticRetrieveMessage(SdkBaseModel):
    content: AgenticRetrieveMessageContent
    role: RoleAmazonBedrockOperationsApiOrStr
    """The role of the message sender (e.g., user or assistant)."""


class AgenticRetrieveMessageDict(TypedDict):
    content: AgenticRetrieveMessageContentDict
    role: RoleAmazonBedrockOperationsApiOrStr
