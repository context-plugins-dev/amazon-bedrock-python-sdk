from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AutomatedReasoningPolicyDeleteRuleAnnotation(SdkBaseModel):
    rule_id: str = Field(alias="ruleId")
    """The unique identifier of the rule to delete from the policy."""


class AutomatedReasoningPolicyDeleteRuleAnnotationDict(TypedDict):
    rule_id: str
