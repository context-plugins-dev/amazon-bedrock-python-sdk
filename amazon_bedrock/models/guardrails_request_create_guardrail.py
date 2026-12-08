from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .guardrail_automated_reasoning_policy_config import (
    GuardrailAutomatedReasoningPolicyConfig,
    GuardrailAutomatedReasoningPolicyConfigDict,
)
from .guardrail_content_policy_config import GuardrailContentPolicyConfig, GuardrailContentPolicyConfigDict
from .guardrail_contextual_grounding_policy_config import (
    GuardrailContextualGroundingPolicyConfig,
    GuardrailContextualGroundingPolicyConfigDict,
)
from .guardrail_cross_region_config import GuardrailCrossRegionConfig, GuardrailCrossRegionConfigDict
from .guardrail_sensitive_information_policy_config import (
    GuardrailSensitiveInformationPolicyConfig,
    GuardrailSensitiveInformationPolicyConfigDict,
)
from .guardrail_topic_policy_config import GuardrailTopicPolicyConfig, GuardrailTopicPolicyConfigDict
from .guardrail_word_policy_config import GuardrailWordPolicyConfig, GuardrailWordPolicyConfigDict
from .tag_model import TagModel, TagModelDict


class GuardrailsRequestCreateGuardrail(SdkBaseModel):
    name: str
    """The name to give the guardrail."""

    description: Optional[str] = UNSET
    """A description of the guardrail."""

    topic_policy_config: Optional[GuardrailTopicPolicyConfig] = Field(default=UNSET, alias="topicPolicyConfig")
    content_policy_config: Optional[GuardrailContentPolicyConfig] = Field(default=UNSET, alias="contentPolicyConfig")
    word_policy_config: Optional[GuardrailWordPolicyConfig] = Field(default=UNSET, alias="wordPolicyConfig")
    sensitive_information_policy_config: Optional[GuardrailSensitiveInformationPolicyConfig] = Field(
        default=UNSET, alias="sensitiveInformationPolicyConfig"
    )
    contextual_grounding_policy_config: Optional[GuardrailContextualGroundingPolicyConfig] = Field(
        default=UNSET, alias="contextualGroundingPolicyConfig"
    )
    automated_reasoning_policy_config: Optional[GuardrailAutomatedReasoningPolicyConfig] = Field(
        default=UNSET, alias="automatedReasoningPolicyConfig"
    )
    cross_region_config: Optional[GuardrailCrossRegionConfig] = Field(default=UNSET, alias="crossRegionConfig")
    blocked_input_messaging: str = Field(alias="blockedInputMessaging")
    """The message to return when the guardrail blocks a prompt."""

    blocked_outputs_messaging: str = Field(alias="blockedOutputsMessaging")
    """The message to return when the guardrail blocks a model response."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="kmsKeyId")
    """The ARN of the KMS key that you use to encrypt the guardrail."""

    tags: Optional[list[TagModel]] = UNSET
    """The tags that you want to attach to the guardrail."""

    client_request_token: Optional[str] = Field(default=UNSET, alias="clientRequestToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than once. If this token
    matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information,
    see Ensuring idempotency in the Amazon S3 User Guide."""


class GuardrailsRequestCreateGuardrailDict(TypedDict):
    name: str
    description: NotRequired[str]
    topic_policy_config: NotRequired[GuardrailTopicPolicyConfigDict]
    content_policy_config: NotRequired[GuardrailContentPolicyConfigDict]
    word_policy_config: NotRequired[GuardrailWordPolicyConfigDict]
    sensitive_information_policy_config: NotRequired[GuardrailSensitiveInformationPolicyConfigDict]
    contextual_grounding_policy_config: NotRequired[GuardrailContextualGroundingPolicyConfigDict]
    automated_reasoning_policy_config: NotRequired[GuardrailAutomatedReasoningPolicyConfigDict]
    cross_region_config: NotRequired[GuardrailCrossRegionConfigDict]
    blocked_input_messaging: str
    blocked_outputs_messaging: str
    kms_key_id: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    client_request_token: NotRequired[str]
