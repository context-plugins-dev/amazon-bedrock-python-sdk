from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automated_reasoning_policy_test_result import (
    AutomatedReasoningPolicyTestResult,
    AutomatedReasoningPolicyTestResultDict,
)


class ListAutomatedReasoningPolicyTestResultsResponse(SdkBaseModel):
    test_results: list[AutomatedReasoningPolicyTestResult] = Field(alias="testResults")
    """A list of test results, each containing information about how the policy performed on specific test scenarios."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token to use in subsequent requests to retrieve additional test results."""


class ListAutomatedReasoningPolicyTestResultsResponseDict(TypedDict):
    test_results: list[AutomatedReasoningPolicyTestResultDict]
    next_token: NotRequired[str]
