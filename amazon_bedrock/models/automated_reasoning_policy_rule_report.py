from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automated_reasoning_policy_statement_reference import (
    AutomatedReasoningPolicyStatementReference,
    AutomatedReasoningPolicyStatementReferenceDict,
)


class AutomatedReasoningPolicyRuleReport(SdkBaseModel):
    rule: str
    """The identifier of the policy rule being analyzed in this report."""

    grounding_statements: Optional[list[AutomatedReasoningPolicyStatementReference]] = Field(
        default=UNSET, alias="groundingStatements"
    )
    """References to statements from the source documents that provide the basis or justification for this rule."""

    grounding_justifications: Optional[list[str]] = Field(default=UNSET, alias="groundingJustifications")
    """Explanations describing how the source statements support and justify this specific rule."""

    accuracy_score: Optional[float] = Field(default=UNSET, alias="accuracyScore")
    """A score from 0.0 to 1.0 indicating how accurately this rule represents the source material."""

    accuracy_justification: Optional[str] = Field(default=UNSET, alias="accuracyJustification")
    """A textual explanation of the accuracy score, describing why the rule received this particular accuracy rating."""


class AutomatedReasoningPolicyRuleReportDict(TypedDict):
    rule: str
    grounding_statements: NotRequired[list[AutomatedReasoningPolicyStatementReferenceDict]]
    grounding_justifications: NotRequired[list[str]]
    accuracy_score: NotRequired[float]
    accuracy_justification: NotRequired[str]
