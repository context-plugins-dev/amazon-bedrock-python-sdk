from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .automated_reasoning_policy_generated_test_case import (
    AutomatedReasoningPolicyGeneratedTestCase,
    AutomatedReasoningPolicyGeneratedTestCaseDict,
)


class AutomatedReasoningPolicyGeneratedTestCases(SdkBaseModel):
    generated_test_cases: list[AutomatedReasoningPolicyGeneratedTestCase] = Field(alias="generatedTestCases")
    """Represents a collection of generated test cases."""


class AutomatedReasoningPolicyGeneratedTestCasesDict(TypedDict):
    generated_test_cases: list[AutomatedReasoningPolicyGeneratedTestCaseDict]
