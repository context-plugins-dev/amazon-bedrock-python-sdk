from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .guardrail_automated_reasoning_finding import (
    GuardrailAutomatedReasoningFinding,
    GuardrailAutomatedReasoningFindingDict,
)


class GuardrailAutomatedReasoningPolicyAssessment(SdkBaseModel):
    findings: Optional[list[GuardrailAutomatedReasoningFinding]] = UNSET
    """List of logical validation results produced by evaluating the input content against automated reasoning
    policies."""


class GuardrailAutomatedReasoningPolicyAssessmentDict(TypedDict):
    findings: NotRequired[list[GuardrailAutomatedReasoningFindingDict]]
