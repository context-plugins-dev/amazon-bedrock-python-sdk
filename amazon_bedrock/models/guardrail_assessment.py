from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .applied_guardrail_details import AppliedGuardrailDetails, AppliedGuardrailDetailsDict
from .guardrail_automated_reasoning_policy_assessment import (
    GuardrailAutomatedReasoningPolicyAssessment,
    GuardrailAutomatedReasoningPolicyAssessmentDict,
)
from .guardrail_content_policy_assessment import GuardrailContentPolicyAssessment, GuardrailContentPolicyAssessmentDict
from .guardrail_contextual_grounding_policy_assessment import (
    GuardrailContextualGroundingPolicyAssessment,
    GuardrailContextualGroundingPolicyAssessmentDict,
)
from .guardrail_invocation_metrics import GuardrailInvocationMetrics, GuardrailInvocationMetricsDict
from .guardrail_sensitive_information_policy_assessment import (
    GuardrailSensitiveInformationPolicyAssessment,
    GuardrailSensitiveInformationPolicyAssessmentDict,
)
from .guardrail_topic_policy_assessment import GuardrailTopicPolicyAssessment, GuardrailTopicPolicyAssessmentDict
from .guardrail_word_policy_assessment import GuardrailWordPolicyAssessment, GuardrailWordPolicyAssessmentDict


class GuardrailAssessment(SdkBaseModel):
    topic_policy: Optional[GuardrailTopicPolicyAssessment] = Field(default=UNSET, alias="topicPolicy")
    content_policy: Optional[GuardrailContentPolicyAssessment] = Field(default=UNSET, alias="contentPolicy")
    word_policy: Optional[GuardrailWordPolicyAssessment] = Field(default=UNSET, alias="wordPolicy")
    sensitive_information_policy: Optional[GuardrailSensitiveInformationPolicyAssessment] = Field(
        default=UNSET, alias="sensitiveInformationPolicy"
    )
    contextual_grounding_policy: Optional[GuardrailContextualGroundingPolicyAssessment] = Field(
        default=UNSET, alias="contextualGroundingPolicy"
    )
    automated_reasoning_policy: Optional[GuardrailAutomatedReasoningPolicyAssessment] = Field(
        default=UNSET, alias="automatedReasoningPolicy"
    )
    invocation_metrics: Optional[GuardrailInvocationMetrics] = Field(default=UNSET, alias="invocationMetrics")
    applied_guardrail_details: Optional[AppliedGuardrailDetails] = Field(default=UNSET, alias="appliedGuardrailDetails")


class GuardrailAssessmentDict(TypedDict):
    topic_policy: NotRequired[GuardrailTopicPolicyAssessmentDict]
    content_policy: NotRequired[GuardrailContentPolicyAssessmentDict]
    word_policy: NotRequired[GuardrailWordPolicyAssessmentDict]
    sensitive_information_policy: NotRequired[GuardrailSensitiveInformationPolicyAssessmentDict]
    contextual_grounding_policy: NotRequired[GuardrailContextualGroundingPolicyAssessmentDict]
    automated_reasoning_policy: NotRequired[GuardrailAutomatedReasoningPolicyAssessmentDict]
    invocation_metrics: NotRequired[GuardrailInvocationMetricsDict]
    applied_guardrail_details: NotRequired[AppliedGuardrailDetailsDict]
