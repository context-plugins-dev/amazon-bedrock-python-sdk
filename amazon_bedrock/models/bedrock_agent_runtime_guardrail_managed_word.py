from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action_bedrock_agent_runtime_guardrail_managed_word import (
    ActionBedrockAgentRuntimeGuardrailManagedWordOrStr,
)
from .enums.type_bedrock_agent_runtime_guardrail_managed_word import TypeBedrockAgentRuntimeGuardrailManagedWordOrStr


class BedrockAgentRuntimeGuardrailManagedWord(SdkBaseModel):
    match: Optional[str] = UNSET
    """The match details for the managed word filter in the Guardrail."""

    type_: Optional[TypeBedrockAgentRuntimeGuardrailManagedWordOrStr] = Field(default=UNSET, alias="type")
    """The type details for the managed word filter in the Guardrail."""

    action: Optional[ActionBedrockAgentRuntimeGuardrailManagedWordOrStr] = UNSET
    """The action details for the managed word filter in the Guardrail."""


class BedrockAgentRuntimeGuardrailManagedWordDict(TypedDict):
    match: NotRequired[str]
    type_: NotRequired[TypeBedrockAgentRuntimeGuardrailManagedWordOrStr]
    action: NotRequired[ActionBedrockAgentRuntimeGuardrailManagedWordOrStr]
