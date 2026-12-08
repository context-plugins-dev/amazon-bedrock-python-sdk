from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AutomatedReasoningPolicyDefinitionRule(SdkBaseModel):
    id: str
    """The unique identifier of the rule within the policy."""

    expression: str
    """The formal logic expression of the rule."""

    alternate_expression: Optional[str] = Field(default=UNSET, alias="alternateExpression")
    """The human-readable form of the rule expression, often in natural language or simplified notation."""


class AutomatedReasoningPolicyDefinitionRuleDict(TypedDict):
    id: str
    expression: str
    alternate_expression: NotRequired[str]
