from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .automated_reasoning_policy_annotation import (
    AutomatedReasoningPolicyAnnotation,
    AutomatedReasoningPolicyAnnotationDict,
)


class AutomatedReasoningPolicyBuildWorkflowRepairContent(SdkBaseModel):
    annotations: list[AutomatedReasoningPolicyAnnotation]
    """Specific annotations or modifications to apply during the policy repair process, such as rule corrections or
    variable updates."""


class AutomatedReasoningPolicyBuildWorkflowRepairContentDict(TypedDict):
    annotations: list[AutomatedReasoningPolicyAnnotationDict]
