from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .content import Content, ContentDict
from .enums.role_amazon_bedrock_events_api import RoleAmazonBedrockEventsApiOrStr


class Conversational(SdkBaseModel):
    content: Content
    """Exactly one member is set."""

    role: RoleAmazonBedrockEventsApiOrStr
    """The role of the participant in the conversation (for example, "user" or "assistant")."""


class ConversationalDict(TypedDict):
    content: ContentDict
    role: RoleAmazonBedrockEventsApiOrStr
