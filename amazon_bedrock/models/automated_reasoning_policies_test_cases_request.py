from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.expected_aggregated_findings_result_automated_reasoning_policies_test_cases_request import (
    ExpectedAggregatedFindingsResultAutomatedReasoningPoliciesTestCasesRequestOrStr,
)


class AutomatedReasoningPoliciesTestCasesRequest(SdkBaseModel):
    guard_content: str = Field(alias="guardContent")
    """The output content that's validated by the Automated Reasoning policy. This represents the foundation model
    response that will be checked for accuracy."""

    query_content: Optional[str] = Field(default=UNSET, alias="queryContent")
    """The input query or prompt that generated the content. This provides context for the validation."""

    expected_aggregated_findings_result: (
        ExpectedAggregatedFindingsResultAutomatedReasoningPoliciesTestCasesRequestOrStr
    ) = Field(alias="expectedAggregatedFindingsResult")
    """The expected result of the Automated Reasoning check. Valid values include: , TOO_COMPLEX, and NO_TRANSLATIONS.
    VALID - The claims are true. The claims are implied by the premises and the Automated Reasoning policy. Given the
    Automated Reasoning policy and premises, it is not possible for these claims to be false. In other words, there are
    no alternative answers that are true that contradict the claims. INVALID - The claims are false. The claims are not
    implied by the premises and Automated Reasoning policy. Furthermore, there exists different claims that are
    consistent with the premises and A"""

    client_request_token: Optional[str] = Field(default=UNSET, alias="clientRequestToken")
    """A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token
    matches a previous request, Amazon Bedrock ignores the request, but does not return an error."""

    confidence_threshold: Optional[float] = Field(default=UNSET, alias="confidenceThreshold")
    """The minimum confidence level for logic validation. Content that meets the threshold is considered a
    high-confidence finding that can be validated."""


class AutomatedReasoningPoliciesTestCasesRequestDict(TypedDict):
    guard_content: str
    query_content: NotRequired[str]
    expected_aggregated_findings_result: ExpectedAggregatedFindingsResultAutomatedReasoningPoliciesTestCasesRequestOrStr
    client_request_token: NotRequired[str]
    confidence_threshold: NotRequired[float]
