from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_runtime_message import BedrockAgentRuntimeMessage, BedrockAgentRuntimeMessageDict


class ConversationHistory(SdkBaseModel):
    messages: Optional[list[BedrockAgentRuntimeMessage]] = UNSET
    """The conversation's messages."""


class ConversationHistoryDict(TypedDict):
    messages: NotRequired[list[BedrockAgentRuntimeMessageDict]]
