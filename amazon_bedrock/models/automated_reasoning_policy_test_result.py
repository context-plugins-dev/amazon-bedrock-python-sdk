from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .automated_reasoning_check_finding import AutomatedReasoningCheckFinding, AutomatedReasoningCheckFindingDict
from .automated_reasoning_policy_test_case import AutomatedReasoningPolicyTestCase, AutomatedReasoningPolicyTestCaseDict
from .enums.aggregated_test_findings_result import AggregatedTestFindingsResultOrStr
from .enums.test_run_result import TestRunResultOrStr
from .enums.test_run_status import TestRunStatusOrStr


class AutomatedReasoningPolicyTestResult(SdkBaseModel):
    test_case: AutomatedReasoningPolicyTestCase = Field(alias="testCase")
    policy_arn: str = Field(alias="policyArn")
    """The Amazon Resource Name (ARN) of the Automated Reasoning policy that was tested."""

    test_run_status: TestRunStatusOrStr = Field(alias="testRunStatus")
    """The overall status of the test run (e.g., COMPLETED, FAILED, IN_PROGRESS)."""

    test_findings: Optional[list[AutomatedReasoningCheckFinding]] = Field(default=UNSET, alias="testFindings")
    """Detailed findings from the test run, including any issues, violations, or unexpected behaviors discovered."""

    test_run_result: Optional[TestRunResultOrStr] = Field(default=UNSET, alias="testRunResult")
    """The overall result of the test run, indicating whether the policy passed or failed validation."""

    aggregated_test_findings_result: Optional[AggregatedTestFindingsResultOrStr] = Field(
        default=UNSET, alias="aggregatedTestFindingsResult"
    )
    """A summary of all test findings, aggregated to provide an overall assessment of policy quality and correctness."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp when the test results were last updated."""


class AutomatedReasoningPolicyTestResultDict(TypedDict):
    test_case: AutomatedReasoningPolicyTestCaseDict
    policy_arn: str
    test_run_status: TestRunStatusOrStr
    test_findings: NotRequired[list[AutomatedReasoningCheckFindingDict]]
    test_run_result: NotRequired[TestRunResultOrStr]
    aggregated_test_findings_result: NotRequired[AggregatedTestFindingsResultOrStr]
    updated_at: RFC3339DateTime
