from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.expected_result import ExpectedResultOrStr


class AutomatedReasoningPolicyScenario(SdkBaseModel):
    expression: str
    """The logical expression or condition that defines this test scenario."""

    alternate_expression: str = Field(alias="alternateExpression")
    """An alternative way to express the same test scenario, used for validation and comparison purposes."""

    expected_result: ExpectedResultOrStr = Field(alias="expectedResult")
    """The expected outcome when this scenario is evaluated against the policy (e.g., PASS, FAIL, VIOLATION)."""

    rule_ids: list[str] = Field(alias="ruleIds")
    """The list of rule identifiers that are expected to be triggered or evaluated by this test scenario."""


class AutomatedReasoningPolicyScenarioDict(TypedDict):
    expression: str
    alternate_expression: str
    expected_result: ExpectedResultOrStr
    rule_ids: list[str]
