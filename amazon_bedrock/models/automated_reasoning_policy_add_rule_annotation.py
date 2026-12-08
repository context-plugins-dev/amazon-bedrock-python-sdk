from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AutomatedReasoningPolicyAddRuleAnnotation(SdkBaseModel):
    expression: str
    """The formal logical expression that defines the rule, using mathematical notation and referencing policy variables
    and types."""


class AutomatedReasoningPolicyAddRuleAnnotationDict(TypedDict):
    expression: str
