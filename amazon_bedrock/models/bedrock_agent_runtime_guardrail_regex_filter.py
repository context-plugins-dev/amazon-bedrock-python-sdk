from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action_bedrock_agent_runtime_guardrail_regex_filter import (
    ActionBedrockAgentRuntimeGuardrailRegexFilterOrStr,
)


class BedrockAgentRuntimeGuardrailRegexFilter(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name details for the regex filter used in the Guardrail."""

    regex: Optional[str] = UNSET
    """The regex details for the regex filter used in the Guardrail."""

    match: Optional[str] = UNSET
    """The match details for the regex filter used in the Guardrail."""

    action: Optional[ActionBedrockAgentRuntimeGuardrailRegexFilterOrStr] = UNSET
    """The action details for the regex filter used in the Guardrail."""


class BedrockAgentRuntimeGuardrailRegexFilterDict(TypedDict):
    name: NotRequired[str]
    regex: NotRequired[str]
    match: NotRequired[str]
    action: NotRequired[ActionBedrockAgentRuntimeGuardrailRegexFilterOrStr]
