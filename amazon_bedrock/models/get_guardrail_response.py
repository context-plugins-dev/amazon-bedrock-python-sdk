from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_bedrock_guardrails_api import StatusAmazonBedrockGuardrailsApiOrStr
from .guardrail_automated_reasoning_policy import (
    GuardrailAutomatedReasoningPolicy,
    GuardrailAutomatedReasoningPolicyDict,
)
from .guardrail_content_policy import GuardrailContentPolicy, GuardrailContentPolicyDict
from .guardrail_contextual_grounding_policy import (
    GuardrailContextualGroundingPolicy,
    GuardrailContextualGroundingPolicyDict,
)
from .guardrail_cross_region_details import GuardrailCrossRegionDetails, GuardrailCrossRegionDetailsDict
from .guardrail_sensitive_information_policy import (
    GuardrailSensitiveInformationPolicy,
    GuardrailSensitiveInformationPolicyDict,
)
from .guardrail_topic_policy import GuardrailTopicPolicy, GuardrailTopicPolicyDict
from .guardrail_word_policy import GuardrailWordPolicy, GuardrailWordPolicyDict


class GetGuardrailResponse(SdkBaseModel):
    name: str
    """The name of the guardrail."""

    description: Optional[str] = UNSET
    """The description of the guardrail."""

    guardrail_id: str = Field(alias="guardrailId")
    """The unique identifier of the guardrail."""

    guardrail_arn: str = Field(alias="guardrailArn")
    """The ARN of the guardrail."""

    version: str
    """The version of the guardrail."""

    status: StatusAmazonBedrockGuardrailsApiOrStr
    """The status of the guardrail."""

    topic_policy: Optional[GuardrailTopicPolicy] = Field(default=UNSET, alias="topicPolicy")
    content_policy: Optional[GuardrailContentPolicy] = Field(default=UNSET, alias="contentPolicy")
    word_policy: Optional[GuardrailWordPolicy] = Field(default=UNSET, alias="wordPolicy")
    sensitive_information_policy: Optional[GuardrailSensitiveInformationPolicy] = Field(
        default=UNSET, alias="sensitiveInformationPolicy"
    )
    contextual_grounding_policy: Optional[GuardrailContextualGroundingPolicy] = Field(
        default=UNSET, alias="contextualGroundingPolicy"
    )
    automated_reasoning_policy: Optional[GuardrailAutomatedReasoningPolicy] = Field(
        default=UNSET, alias="automatedReasoningPolicy"
    )
    cross_region_details: Optional[GuardrailCrossRegionDetails] = Field(default=UNSET, alias="crossRegionDetails")
    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The date and time at which the guardrail was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The date and time at which the guardrail was updated."""

    status_reasons: Optional[list[str]] = Field(default=UNSET, alias="statusReasons")
    """Appears if the status is FAILED. A list of reasons for why the guardrail failed to be created, updated,
    versioned, or deleted."""

    failure_recommendations: Optional[list[str]] = Field(default=UNSET, alias="failureRecommendations")
    """Appears if the status of the guardrail is FAILED. A list of recommendations to carry out before retrying the
    request."""

    blocked_input_messaging: str = Field(alias="blockedInputMessaging")
    """The message that the guardrail returns when it blocks a prompt."""

    blocked_outputs_messaging: str = Field(alias="blockedOutputsMessaging")
    """The message that the guardrail returns when it blocks a model response."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """The ARN of the KMS key that encrypts the guardrail."""


class GetGuardrailResponseDict(TypedDict):
    name: str
    description: NotRequired[str]
    guardrail_id: str
    guardrail_arn: str
    version: str
    status: StatusAmazonBedrockGuardrailsApiOrStr
    topic_policy: NotRequired[GuardrailTopicPolicyDict]
    content_policy: NotRequired[GuardrailContentPolicyDict]
    word_policy: NotRequired[GuardrailWordPolicyDict]
    sensitive_information_policy: NotRequired[GuardrailSensitiveInformationPolicyDict]
    contextual_grounding_policy: NotRequired[GuardrailContextualGroundingPolicyDict]
    automated_reasoning_policy: NotRequired[GuardrailAutomatedReasoningPolicyDict]
    cross_region_details: NotRequired[GuardrailCrossRegionDetailsDict]
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    status_reasons: NotRequired[list[str]]
    failure_recommendations: NotRequired[list[str]]
    blocked_input_messaging: str
    blocked_outputs_messaging: str
    kms_key_arn: NotRequired[str]
