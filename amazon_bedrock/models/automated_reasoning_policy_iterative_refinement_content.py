from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automated_reasoning_policy_build_workflow_document import (
    AutomatedReasoningPolicyBuildWorkflowDocument,
    AutomatedReasoningPolicyBuildWorkflowDocumentDict,
)


class AutomatedReasoningPolicyIterativeRefinementContent(SdkBaseModel):
    documents: list[AutomatedReasoningPolicyBuildWorkflowDocument]
    """Source documents used for iterative policy refinement. These documents provide context for refining the policy
    definition."""

    feedback: Optional[str] = UNSET
    """Optional feedback to guide the iterative refinement workflow. Provide specific instructions or constraints for
    policy refinement."""


class AutomatedReasoningPolicyIterativeRefinementContentDict(TypedDict):
    documents: list[AutomatedReasoningPolicyBuildWorkflowDocumentDict]
    feedback: NotRequired[str]
