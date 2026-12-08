from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action_bedrock_agent_runtime_guardrail_custom_word import ActionBedrockAgentRuntimeGuardrailCustomWordOrStr


class BedrockAgentRuntimeGuardrailCustomWord(SdkBaseModel):
    match: Optional[str] = UNSET
    """The match details for the custom word filter in the Guardrail."""

    action: Optional[ActionBedrockAgentRuntimeGuardrailCustomWordOrStr] = UNSET
    """The action details for the custom word filter in the Guardrail."""


class BedrockAgentRuntimeGuardrailCustomWordDict(TypedDict):
    match: NotRequired[str]
    action: NotRequired[ActionBedrockAgentRuntimeGuardrailCustomWordOrStr]
