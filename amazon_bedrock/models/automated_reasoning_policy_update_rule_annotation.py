from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AutomatedReasoningPolicyUpdateRuleAnnotation(SdkBaseModel):
    rule_id: str = Field(alias="ruleId")
    """The unique identifier of the rule to update."""

    expression: str
    """The new formal logical expression for the rule, replacing the previous expression."""


class AutomatedReasoningPolicyUpdateRuleAnnotationDict(TypedDict):
    rule_id: str
    expression: str
