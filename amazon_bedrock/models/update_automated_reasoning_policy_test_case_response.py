from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateAutomatedReasoningPolicyTestCaseResponse(SdkBaseModel):
    policy_arn: str = Field(alias="policyArn")
    """The Amazon Resource Name (ARN) of the policy that contains the updated test."""

    test_case_id: str = Field(alias="testCaseId")
    """The unique identifier of the updated test."""


class UpdateAutomatedReasoningPolicyTestCaseResponseDict(TypedDict):
    policy_arn: str
    test_case_id: str
