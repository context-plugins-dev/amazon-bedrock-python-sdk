from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.expected_aggregated_findings_result_automated_reasoning_policies_test_cases_request_variant_vxtkcw import (
    ExpectedAggregatedFindingsResultAutomatedReasoningPoliciesTestCasesRequestVariantVxtkcwOrStr,
)


class AutomatedReasoningPoliciesTestCasesRequestUpdateAutomatedReasoningPolicyTestCase(SdkBaseModel):
    guard_content: str = Field(alias="guardContent")
    """The updated content to be validated by the Automated Reasoning policy."""

    query_content: Optional[str] = Field(default=UNSET, alias="queryContent")
    """The updated input query or prompt that generated the content."""

    last_updated_at: RFC3339DateTime = Field(alias="lastUpdatedAt")
    """The timestamp when the test was last updated. This is used as a concurrency token to prevent conflicting
    modifications."""

    expected_aggregated_findings_result: (
        ExpectedAggregatedFindingsResultAutomatedReasoningPoliciesTestCasesRequestVariantVxtkcwOrStr
    ) = Field(alias="expectedAggregatedFindingsResult")
    """The updated expected result of the Automated Reasoning check."""

    confidence_threshold: Optional[float] = Field(default=UNSET, alias="confidenceThreshold")
    """The updated minimum confidence level for logic validation. If null is provided, the threshold will be removed."""

    client_request_token: Optional[str] = Field(default=UNSET, alias="clientRequestToken")
    """A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token
    matches a previous request, Amazon Bedrock ignores the request, but does not return an error."""


class AutomatedReasoningPoliciesTestCasesRequestUpdateAutomatedReasoningPolicyTestCaseDict(TypedDict):
    guard_content: str
    query_content: NotRequired[str]
    last_updated_at: RFC3339DateTime
    expected_aggregated_findings_result: (
        ExpectedAggregatedFindingsResultAutomatedReasoningPoliciesTestCasesRequestVariantVxtkcwOrStr
    )
    confidence_threshold: NotRequired[float]
    client_request_token: NotRequired[str]
