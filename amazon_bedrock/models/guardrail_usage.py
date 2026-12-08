from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GuardrailUsage(SdkBaseModel):
    topic_policy_units: int = Field(alias="topicPolicyUnits")
    """The topic policy units processed by the guardrail."""

    content_policy_units: int = Field(alias="contentPolicyUnits")
    """The content policy units processed by the guardrail."""

    word_policy_units: int = Field(alias="wordPolicyUnits")
    """The word policy units processed by the guardrail."""

    sensitive_information_policy_units: int = Field(alias="sensitiveInformationPolicyUnits")
    """The sensitive information policy units processed by the guardrail."""

    sensitive_information_policy_free_units: int = Field(alias="sensitiveInformationPolicyFreeUnits")
    """The sensitive information policy free units processed by the guardrail."""

    contextual_grounding_policy_units: int = Field(alias="contextualGroundingPolicyUnits")
    """The contextual grounding policy units processed by the guardrail."""

    content_policy_image_units: Optional[int] = Field(default=UNSET, alias="contentPolicyImageUnits")
    """The content policy image units processed by the guardrail."""

    automated_reasoning_policy_units: Optional[int] = Field(default=UNSET, alias="automatedReasoningPolicyUnits")
    """The number of text units processed by the automated reasoning policy."""

    automated_reasoning_policies: Optional[int] = Field(default=UNSET, alias="automatedReasoningPolicies")
    """The number of automated reasoning policies that were processed during the guardrail evaluation."""


class GuardrailUsageDict(TypedDict):
    topic_policy_units: int
    content_policy_units: int
    word_policy_units: int
    sensitive_information_policy_units: int
    sensitive_information_policy_free_units: int
    contextual_grounding_policy_units: int
    content_policy_image_units: NotRequired[int]
    automated_reasoning_policy_units: NotRequired[int]
    automated_reasoning_policies: NotRequired[int]
