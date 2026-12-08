from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_runtime_guardrail_contextual_grounding_filter import (
    BedrockRuntimeGuardrailContextualGroundingFilter,
    BedrockRuntimeGuardrailContextualGroundingFilterDict,
)


class GuardrailContextualGroundingPolicyAssessment(SdkBaseModel):
    filters: Optional[list[BedrockRuntimeGuardrailContextualGroundingFilter]] = UNSET
    """The filter details for the guardrails contextual grounding filter."""


class GuardrailContextualGroundingPolicyAssessmentDict(TypedDict):
    filters: NotRequired[list[BedrockRuntimeGuardrailContextualGroundingFilterDict]]
