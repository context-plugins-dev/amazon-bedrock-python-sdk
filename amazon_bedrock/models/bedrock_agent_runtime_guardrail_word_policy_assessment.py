from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_runtime_guardrail_custom_word import (
    BedrockAgentRuntimeGuardrailCustomWord,
    BedrockAgentRuntimeGuardrailCustomWordDict,
)
from .bedrock_agent_runtime_guardrail_managed_word import (
    BedrockAgentRuntimeGuardrailManagedWord,
    BedrockAgentRuntimeGuardrailManagedWordDict,
)


class BedrockAgentRuntimeGuardrailWordPolicyAssessment(SdkBaseModel):
    custom_words: Optional[list[BedrockAgentRuntimeGuardrailCustomWord]] = Field(default=UNSET, alias="customWords")
    """The custom word details for words defined in the Guardrail filter."""

    managed_word_lists: Optional[list[BedrockAgentRuntimeGuardrailManagedWord]] = Field(
        default=UNSET, alias="managedWordLists"
    )
    """The managed word lists for words defined in the Guardrail filter."""


class BedrockAgentRuntimeGuardrailWordPolicyAssessmentDict(TypedDict):
    custom_words: NotRequired[list[BedrockAgentRuntimeGuardrailCustomWordDict]]
    managed_word_lists: NotRequired[list[BedrockAgentRuntimeGuardrailManagedWordDict]]
