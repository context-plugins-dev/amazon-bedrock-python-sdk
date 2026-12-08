from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateAutomatedReasoningPolicyTestCaseResponse(SdkBaseModel):
    policy_arn: str = Field(alias="policyArn")
    """The Amazon Resource Name (ARN) of the policy for which the test was created."""

    test_case_id: str = Field(alias="testCaseId")
    """The unique identifier of the created test."""


class CreateAutomatedReasoningPolicyTestCaseResponseDict(TypedDict):
    policy_arn: str
    test_case_id: str
