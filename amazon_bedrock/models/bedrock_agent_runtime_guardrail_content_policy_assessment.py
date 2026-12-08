from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_runtime_guardrail_content_filter import (
    BedrockAgentRuntimeGuardrailContentFilter,
    BedrockAgentRuntimeGuardrailContentFilterDict,
)


class BedrockAgentRuntimeGuardrailContentPolicyAssessment(SdkBaseModel):
    filters: Optional[list[BedrockAgentRuntimeGuardrailContentFilter]] = UNSET
    """The filter details of the policy assessment used in the Guardrails filter."""


class BedrockAgentRuntimeGuardrailContentPolicyAssessmentDict(TypedDict):
    filters: NotRequired[list[BedrockAgentRuntimeGuardrailContentFilterDict]]
