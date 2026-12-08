from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automated_reasoning_policy_statement_reference import (
    AutomatedReasoningPolicyStatementReference,
    AutomatedReasoningPolicyStatementReferenceDict,
)


class AutomatedReasoningPolicyVariableReport(SdkBaseModel):
    policy_variable: str = Field(alias="policyVariable")
    """The name of the policy variable being analyzed in this report."""

    grounding_statements: Optional[list[AutomatedReasoningPolicyStatementReference]] = Field(
        default=UNSET, alias="groundingStatements"
    )
    """References to statements from the source documents that provide the basis or justification for this variable."""

    grounding_justifications: Optional[list[str]] = Field(default=UNSET, alias="groundingJustifications")
    """Explanations describing how the source statements support and justify this specific variable definition."""

    accuracy_score: Optional[float] = Field(default=UNSET, alias="accuracyScore")
    """A score from 0.0 to 1.0 indicating how accurately this variable represents concepts from the source material."""

    accuracy_justification: Optional[str] = Field(default=UNSET, alias="accuracyJustification")
    """A textual explanation of the accuracy score, describing why the variable received this particular accuracy
    rating."""


class AutomatedReasoningPolicyVariableReportDict(TypedDict):
    policy_variable: str
    grounding_statements: NotRequired[list[AutomatedReasoningPolicyStatementReferenceDict]]
    grounding_justifications: NotRequired[list[str]]
    accuracy_score: NotRequired[float]
    accuracy_justification: NotRequired[str]
