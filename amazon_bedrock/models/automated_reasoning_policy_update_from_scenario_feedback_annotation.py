from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AutomatedReasoningPolicyUpdateFromScenarioFeedbackAnnotation(SdkBaseModel):
    rule_ids: Optional[list[str]] = Field(default=UNSET, alias="ruleIds")
    """The list of rule identifiers that were involved in the scenario being evaluated."""

    scenario_expression: str = Field(alias="scenarioExpression")
    """The logical expression that defines the test scenario that generated this feedback."""

    feedback: Optional[str] = UNSET
    """The feedback information about scenario performance, including any issues or improvements identified."""


class AutomatedReasoningPolicyUpdateFromScenarioFeedbackAnnotationDict(TypedDict):
    rule_ids: NotRequired[list[str]]
    scenario_expression: str
    feedback: NotRequired[str]
