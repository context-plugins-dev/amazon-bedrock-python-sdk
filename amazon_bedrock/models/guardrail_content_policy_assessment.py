from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .bedrock_runtime_guardrail_content_filter import (
    BedrockRuntimeGuardrailContentFilter,
    BedrockRuntimeGuardrailContentFilterDict,
)


class GuardrailContentPolicyAssessment(SdkBaseModel):
    filters: list[BedrockRuntimeGuardrailContentFilter]
    """The content policy filters."""


class GuardrailContentPolicyAssessmentDict(TypedDict):
    filters: list[BedrockRuntimeGuardrailContentFilterDict]
