from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .automated_reasoning_policy_test_case import AutomatedReasoningPolicyTestCase, AutomatedReasoningPolicyTestCaseDict


class GetAutomatedReasoningPolicyTestCaseResponse(SdkBaseModel):
    policy_arn: str = Field(alias="policyArn")
    """The Amazon Resource Name (ARN) of the policy that contains the test."""

    test_case: AutomatedReasoningPolicyTestCase = Field(alias="testCase")


class GetAutomatedReasoningPolicyTestCaseResponseDict(TypedDict):
    policy_arn: str
    test_case: AutomatedReasoningPolicyTestCaseDict
