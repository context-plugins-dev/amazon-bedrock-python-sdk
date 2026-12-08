from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automated_reasoning_policy_build_workflow_document import (
    AutomatedReasoningPolicyBuildWorkflowDocument,
    AutomatedReasoningPolicyBuildWorkflowDocumentDict,
)


class AutomatedReasoningPolicyGenerateFidelityReportContent(SdkBaseModel):
    """Exactly one member is set."""

    documents: Optional[list[AutomatedReasoningPolicyBuildWorkflowDocument]] = UNSET
    """Source documents to analyze for generating a new fidelity report. The documents will be processed to create
    atomic statements and grounding information."""


class AutomatedReasoningPolicyGenerateFidelityReportContentDict(TypedDict):
    documents: NotRequired[list[AutomatedReasoningPolicyBuildWorkflowDocumentDict]]
