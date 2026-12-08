from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_session_content_block import BedrockSessionContentBlock, BedrockSessionContentBlockDict


class InvocationStepPayload(SdkBaseModel):
    """Exactly one member is set."""

    content_blocks: Optional[list[BedrockSessionContentBlock]] = Field(default=UNSET, alias="contentBlocks")
    """The content for the invocation step."""


class InvocationStepPayloadDict(TypedDict):
    content_blocks: NotRequired[list[BedrockSessionContentBlockDict]]
