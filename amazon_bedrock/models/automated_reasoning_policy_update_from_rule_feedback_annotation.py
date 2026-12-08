from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AutomatedReasoningPolicyUpdateFromRuleFeedbackAnnotation(SdkBaseModel):
    rule_ids: Optional[list[str]] = Field(default=UNSET, alias="ruleIds")
    """The list of rule identifiers that the feedback applies to."""

    feedback: str
    """The feedback information about rule performance, including suggestions for improvements or corrections."""


class AutomatedReasoningPolicyUpdateFromRuleFeedbackAnnotationDict(TypedDict):
    rule_ids: NotRequired[list[str]]
    feedback: str
