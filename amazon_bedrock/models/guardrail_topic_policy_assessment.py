from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .bedrock_runtime_guardrail_topic import BedrockRuntimeGuardrailTopic, BedrockRuntimeGuardrailTopicDict


class GuardrailTopicPolicyAssessment(SdkBaseModel):
    topics: list[BedrockRuntimeGuardrailTopic]
    """The topics in the assessment."""


class GuardrailTopicPolicyAssessmentDict(TypedDict):
    topics: list[BedrockRuntimeGuardrailTopicDict]
