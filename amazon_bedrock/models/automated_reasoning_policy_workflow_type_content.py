from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automated_reasoning_policy_build_workflow_document import (
    AutomatedReasoningPolicyBuildWorkflowDocument,
    AutomatedReasoningPolicyBuildWorkflowDocumentDict,
)
from .automated_reasoning_policy_build_workflow_repair_content import (
    AutomatedReasoningPolicyBuildWorkflowRepairContent,
    AutomatedReasoningPolicyBuildWorkflowRepairContentDict,
)
from .automated_reasoning_policy_generate_fidelity_report_content import (
    AutomatedReasoningPolicyGenerateFidelityReportContent,
    AutomatedReasoningPolicyGenerateFidelityReportContentDict,
)
from .automated_reasoning_policy_iterative_refinement_content import (
    AutomatedReasoningPolicyIterativeRefinementContent,
    AutomatedReasoningPolicyIterativeRefinementContentDict,
)


class AutomatedReasoningPolicyWorkflowTypeContent(SdkBaseModel):
    """Exactly one member is set."""

    documents: Optional[list[AutomatedReasoningPolicyBuildWorkflowDocument]] = UNSET
    """The list of documents to be processed in a document ingestion workflow."""

    policy_repair_assets: Optional[AutomatedReasoningPolicyBuildWorkflowRepairContent] = Field(
        default=UNSET, alias="policyRepairAssets"
    )
    generate_fidelity_report_content: Optional[AutomatedReasoningPolicyGenerateFidelityReportContent] = Field(
        default=UNSET, alias="generateFidelityReportContent"
    )
    """Exactly one member is set."""

    iterative_refinement_content: Optional[AutomatedReasoningPolicyIterativeRefinementContent] = Field(
        default=UNSET, alias="iterativeRefinementContent"
    )


class AutomatedReasoningPolicyWorkflowTypeContentDict(TypedDict):
    documents: NotRequired[list[AutomatedReasoningPolicyBuildWorkflowDocumentDict]]
    policy_repair_assets: NotRequired[AutomatedReasoningPolicyBuildWorkflowRepairContentDict]
    generate_fidelity_report_content: NotRequired[AutomatedReasoningPolicyGenerateFidelityReportContentDict]
    iterative_refinement_content: NotRequired[AutomatedReasoningPolicyIterativeRefinementContentDict]
