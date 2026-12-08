from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_runtime_guardrail_content_policy_assessment import (
    BedrockAgentRuntimeGuardrailContentPolicyAssessment,
    BedrockAgentRuntimeGuardrailContentPolicyAssessmentDict,
)
from .bedrock_agent_runtime_guardrail_sensitive_information_policy_assessment import (
    BedrockAgentRuntimeGuardrailSensitiveInformationPolicyAssessment,
    BedrockAgentRuntimeGuardrailSensitiveInformationPolicyAssessmentDict,
)
from .bedrock_agent_runtime_guardrail_topic_policy_assessment import (
    BedrockAgentRuntimeGuardrailTopicPolicyAssessment,
    BedrockAgentRuntimeGuardrailTopicPolicyAssessmentDict,
)
from .bedrock_agent_runtime_guardrail_word_policy_assessment import (
    BedrockAgentRuntimeGuardrailWordPolicyAssessment,
    BedrockAgentRuntimeGuardrailWordPolicyAssessmentDict,
)


class BedrockAgentRuntimeGuardrailAssessment(SdkBaseModel):
    topic_policy: Optional[BedrockAgentRuntimeGuardrailTopicPolicyAssessment] = Field(
        default=UNSET, alias="topicPolicy"
    )
    content_policy: Optional[BedrockAgentRuntimeGuardrailContentPolicyAssessment] = Field(
        default=UNSET, alias="contentPolicy"
    )
    word_policy: Optional[BedrockAgentRuntimeGuardrailWordPolicyAssessment] = Field(default=UNSET, alias="wordPolicy")
    sensitive_information_policy: Optional[BedrockAgentRuntimeGuardrailSensitiveInformationPolicyAssessment] = Field(
        default=UNSET, alias="sensitiveInformationPolicy"
    )


class BedrockAgentRuntimeGuardrailAssessmentDict(TypedDict):
    topic_policy: NotRequired[BedrockAgentRuntimeGuardrailTopicPolicyAssessmentDict]
    content_policy: NotRequired[BedrockAgentRuntimeGuardrailContentPolicyAssessmentDict]
    word_policy: NotRequired[BedrockAgentRuntimeGuardrailWordPolicyAssessmentDict]
    sensitive_information_policy: NotRequired[BedrockAgentRuntimeGuardrailSensitiveInformationPolicyAssessmentDict]
