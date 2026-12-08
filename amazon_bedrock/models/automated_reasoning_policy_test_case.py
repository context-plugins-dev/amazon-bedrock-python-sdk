from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.expected_aggregated_findings_result_automated_reasoning_policy_test_case import (
    ExpectedAggregatedFindingsResultAutomatedReasoningPolicyTestCaseOrStr,
)


class AutomatedReasoningPolicyTestCase(SdkBaseModel):
    test_case_id: str = Field(alias="testCaseId")
    """The unique identifier of the test."""

    guard_content: str = Field(alias="guardContent")
    """The output content to be validated by the policy, typically representing a foundation model response."""

    query_content: Optional[str] = Field(default=UNSET, alias="queryContent")
    """The input query or prompt that generated the content. This provides context for the validation."""

    expected_aggregated_findings_result: Optional[
        ExpectedAggregatedFindingsResultAutomatedReasoningPolicyTestCaseOrStr
    ] = Field(default=UNSET, alias="expectedAggregatedFindingsResult")
    """The expected result of the Automated Reasoning check for this test."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the test was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp when the test was last updated."""

    confidence_threshold: Optional[float] = Field(default=UNSET, alias="confidenceThreshold")
    """The minimum confidence level for logic validation. Content meeting this threshold is considered high-confidence
    and can be validated."""


class AutomatedReasoningPolicyTestCaseDict(TypedDict):
    test_case_id: str
    guard_content: str
    query_content: NotRequired[str]
    expected_aggregated_findings_result: NotRequired[
        ExpectedAggregatedFindingsResultAutomatedReasoningPolicyTestCaseOrStr
    ]
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    confidence_threshold: NotRequired[float]
