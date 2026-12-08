from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .automated_reasoning_policy_report_source_document import (
    AutomatedReasoningPolicyReportSourceDocument,
    AutomatedReasoningPolicyReportSourceDocumentDict,
)
from .automated_reasoning_policy_rule_report import (
    AutomatedReasoningPolicyRuleReport,
    AutomatedReasoningPolicyRuleReportDict,
)
from .automated_reasoning_policy_variable_report import (
    AutomatedReasoningPolicyVariableReport,
    AutomatedReasoningPolicyVariableReportDict,
)


class AutomatedReasoningPolicyFidelityReport(SdkBaseModel):
    coverage_score: float = Field(alias="coverageScore")
    """A score from 0.0 to 1.0 indicating how well the policy covers the statements in the source documents. A higher
    score means more of the source content is represented in the policy."""

    accuracy_score: float = Field(alias="accuracyScore")
    """A score from 0.0 to 1.0 indicating how accurate the policy rules are relative to the source documents. A higher
    score means the policy rules more faithfully represent the source material."""

    rule_reports: dict[str, AutomatedReasoningPolicyRuleReport] = Field(alias="ruleReports")
    """A mapping from rule identifiers to detailed fidelity reports for each rule, showing which source statements
    ground each rule and how accurate it is."""

    variable_reports: dict[str, AutomatedReasoningPolicyVariableReport] = Field(alias="variableReports")
    """A mapping from variable names to detailed fidelity reports for each variable, showing which source statements
    ground each variable and how accurate it is."""

    document_sources: list[AutomatedReasoningPolicyReportSourceDocument] = Field(alias="documentSources")
    """A list of source documents with their content broken down into atomic statements and annotated with line numbers
    for precise referencing."""


class AutomatedReasoningPolicyFidelityReportDict(TypedDict):
    coverage_score: float
    accuracy_score: float
    rule_reports: dict[str, AutomatedReasoningPolicyRuleReportDict]
    variable_reports: dict[str, AutomatedReasoningPolicyVariableReportDict]
    document_sources: list[AutomatedReasoningPolicyReportSourceDocumentDict]
