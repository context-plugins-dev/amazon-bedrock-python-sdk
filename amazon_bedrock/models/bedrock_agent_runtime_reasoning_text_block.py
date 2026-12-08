from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BedrockAgentRuntimeReasoningTextBlock(SdkBaseModel):
    text: str
    """Text describing the reasoning that the model used to return the content in the content block."""

    signature: Optional[str] = UNSET
    """A hash of all the messages in the conversation to ensure that the content in the reasoning text block isn't
    tampered with. You must submit the signature in subsequent Converse requests, in addition to the previous messages.
    If the previous messages are tampered with, the response throws an error."""


class BedrockAgentRuntimeReasoningTextBlockDict(TypedDict):
    text: str
    signature: NotRequired[str]
