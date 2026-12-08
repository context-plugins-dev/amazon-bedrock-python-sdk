from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .automated_reasoning_policy_test_result import (
    AutomatedReasoningPolicyTestResult,
    AutomatedReasoningPolicyTestResultDict,
)


class GetAutomatedReasoningPolicyTestResultResponse(SdkBaseModel):
    test_result: AutomatedReasoningPolicyTestResult = Field(alias="testResult")


class GetAutomatedReasoningPolicyTestResultResponseDict(TypedDict):
    test_result: AutomatedReasoningPolicyTestResultDict
