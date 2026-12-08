from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .content import Content, ContentDict
from .enums.role_conversational import RoleConversationalOrStr


class ConversationalAmazonBedrockOperationsApi(SdkBaseModel):
    content: Content
    """Exactly one member is set."""

    role: RoleConversationalOrStr
    """The role of the participant in the conversation (for example, "user" or "assistant")."""


class ConversationalAmazonBedrockOperationsApiDict(TypedDict):
    content: ContentDict
    role: RoleConversationalOrStr
