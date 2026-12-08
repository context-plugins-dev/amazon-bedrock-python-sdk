from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_runtime_guardrail_topic import (
    BedrockAgentRuntimeGuardrailTopic,
    BedrockAgentRuntimeGuardrailTopicDict,
)


class BedrockAgentRuntimeGuardrailTopicPolicyAssessment(SdkBaseModel):
    topics: Optional[list[BedrockAgentRuntimeGuardrailTopic]] = UNSET
    """The topic details of the policy assessment used in the Guardrail."""


class BedrockAgentRuntimeGuardrailTopicPolicyAssessmentDict(TypedDict):
    topics: NotRequired[list[BedrockAgentRuntimeGuardrailTopicDict]]
