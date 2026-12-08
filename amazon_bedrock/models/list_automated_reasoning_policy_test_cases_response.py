from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automated_reasoning_policy_test_case import AutomatedReasoningPolicyTestCase, AutomatedReasoningPolicyTestCaseDict


class ListAutomatedReasoningPolicyTestCasesResponse(SdkBaseModel):
    test_cases: list[AutomatedReasoningPolicyTestCase] = Field(alias="testCases")
    """A list of tests for the specified policy."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token to use in a subsequent request to retrieve the next page of results."""


class ListAutomatedReasoningPolicyTestCasesResponseDict(TypedDict):
    test_cases: list[AutomatedReasoningPolicyTestCaseDict]
    next_token: NotRequired[str]
