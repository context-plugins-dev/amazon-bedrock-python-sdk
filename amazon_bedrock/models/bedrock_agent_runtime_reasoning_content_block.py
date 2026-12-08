from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_runtime_reasoning_text_block import (
    BedrockAgentRuntimeReasoningTextBlock,
    BedrockAgentRuntimeReasoningTextBlockDict,
)


class BedrockAgentRuntimeReasoningContentBlock(SdkBaseModel):
    """Exactly one member is set."""

    reasoning_text: Optional[BedrockAgentRuntimeReasoningTextBlock] = Field(default=UNSET, alias="reasoningText")
    redacted_content: Optional[str] = Field(default=UNSET, alias="redactedContent")
    """The content in the reasoning that was encrypted by the model provider for trust and safety reasons."""


class BedrockAgentRuntimeReasoningContentBlockDict(TypedDict):
    reasoning_text: NotRequired[BedrockAgentRuntimeReasoningTextBlockDict]
    redacted_content: NotRequired[str]
